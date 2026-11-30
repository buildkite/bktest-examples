#!/usr/bin/env bash
set -euo pipefail
set +x

revision=f2324dce733e27a8f4807ca03af3d3e90cf854ca
root=$PWD
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
git -C "$work" init --quiet
git -C "$work" -c credential.helper= fetch --no-tags --depth=1 https://github.com/buildkite/bktest.git "$revision"
git -C "$work" checkout --quiet --detach FETCH_HEAD
[[ $(git -C "$work" rev-parse HEAD) == "$revision" ]]
go_version=$(awk '$1 == "golang" { print $2 }' "$work/.tool-versions")
(cd "$work" && MISE_YES=1 mise exec "go@$go_version" -- go build -o "$work/bktest-main" ./cmd/bktest)
printf 'Built bktest from main revision %s\n' "$revision"

cd rspec-collector
bundle install
unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN BUILDKITE_TEST_ENGINE_BASE_URL BUILDKITE_TEST_ENGINE_UPLOAD_BASE_URL
unset BUILDKITE_TEST_ENGINE_DEBUG_ENABLED
export BUILDKITE_TEST_SCHEDULER_BASE_URL=https://test-scheduler.api.buildkite.com
client=("$work/bktest-main" pool "$1" --oidc-lifetime 5m --buildkite-agent-command "$root/.buildkite/scheduler-main-ci-agent.sh")

case "$1" in
  plan)
    "${client[@]}" --pool-lease-max-attempts 2 --pipeline-upload "$root/.buildkite/scheduler-main-ci-worker.yml"
    ;;
  run)
    [[ ${BUILDKITE_TEST_ENGINE_POOL_ID:-} =~ ^[a-f0-9-]{36}$ && ${BUILDKITE_TEST_ENGINE_POOL_FALLBACK:-} != true ]]
    "${client[@]}" -- bundle exec buildkite-rspec 2>&1 | tee "$work/worker.log"
    grep -q 'Acquired lease ' "$work/worker.log"
    grep -Eq 'Completed lease .*\(passed: [1-9]' "$work/worker.log"
    echo 'PASS: pinned bktest acquired and completed leases on the dedicated Scheduler host'
    # An already-consumed pool makes the real worker read its per-job verdict.
    "${client[@]}" -- bundle exec buildkite-rspec 2>&1 | tee "$work/consumed.log"
    grep -q 'No tests to run on this node' "$work/consumed.log"
    echo 'PASS: pinned bktest accepted the consumed pool and job verdict'
    ;;
  *) exit 2 ;;
esac
