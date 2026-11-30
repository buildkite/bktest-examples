#!/usr/bin/env bash
set -euo pipefail
set +x

if [[ ${1:-} == oidc && ${2:-} == request-token ]]; then
  expected="https://api.buildkite.com/v2/analytics/organizations/${BUILDKITE_ORGANIZATION_SLUG:?}/suites/${BUILDKITE_TEST_ENGINE_SUITE_SLUG:?}"
  if [[ ${3:-} != --audience || ${4:-} != "$expected" || ${5:-} != --lifetime || ${6:-} != 300 ]]; then
    echo 'Unexpected Scheduler OIDC audience or lifetime' >&2
    exit 1
  fi
fi
exec buildkite-agent "$@"
