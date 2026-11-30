#!/usr/bin/env bash
# Run in a fresh bktest-examples pool worker; never export or log the JWT.
set +x
set -euo pipefail

shared=api.buildkite.com
scheduler=test-scheduler.api.buildkite.com
target=d2kmrxmj22sabo.cloudfront.net
org=${BUILDKITE_ORGANIZATION_SLUG:?Run inside the fixture job}
suite=${BUILDKITE_TEST_ENGINE_SUITE_SLUG:?Missing fixture suite slug}
pool=${BUILDKITE_TEST_ENGINE_POOL_ID:?Missing planned pool ID}
[[ $org =~ ^[a-z0-9_-]+$ && $suite =~ ^[a-z0-9_-]+$ && $pool =~ ^[a-f0-9-]{36}$ ]]

path="/v2/organizations/$org/test-scheduler/pools/$pool"
connect=(--connect-to "$scheduler:443:$target:443")
request=(curl --disable --silent --show-error --noproxy '*' --connect-timeout 5 --max-time 15)

expect_status() {
  local label=$1 expected=$2 actual
  shift 2
  actual=$("${request[@]}" --output /dev/null --write-out '%{http_code}' "$@")
  if [[ $actual != "$expected" ]]; then
    printf 'FAIL %s: expected %s, got %s\n' "$label" "$expected" "$actual" >&2
    exit 1
  fi
  printf 'PASS %s: %s\n' "$label" "$actual"
}

expect_status 'unrelated path' 403 "${connect[@]}" "https://$scheduler/v2/user"
expect_status 'near-prefix path' 403 "${connect[@]}" "https://$scheduler${path/test-scheduler/test-scheduler-other}"
expect_status 'Scheduler request without credentials' 401 "${connect[@]}" "https://$scheduler$path"

token=$(buildkite-agent oidc request-token \
  --audience "https://$shared/v2/analytics/organizations/$org/suites/$suite" \
  --claim organization_id,pipeline_id,build_id,job_id --lifetime 300)
[[ $token =~ ^[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$ ]]

read_pool() {
  local body
  # Pass the header on stdin, not in curl's arguments. Do not follow redirects.
  body=$(printf 'Authorization: Bearer %s\n' "$token" | "${request[@]}" --header @- \
    --write-out $'\n%{http_code}' "$@")
  if [[ ${body##*$'\n'} != 200 ]]; then
    printf 'FAIL pool read: HTTP %s\n' "${body##*$'\n'}" >&2
    return 1
  fi
  jq -er '.id | strings' <<<"${body%$'\n'*}"
}

shared_pool=$(read_pool "https://$shared$path")
scheduler_pool=$(read_pool "${connect[@]}" "https://$scheduler$path")
unset token
if [[ $shared_pool != "$pool" || $scheduler_pool != "$pool" ]]; then
  echo 'FAIL: the two hosts did not both return the planned pool' >&2
  exit 1
fi
echo 'PASS: shared and Scheduler hosts returned the same planned pool using one job token'
