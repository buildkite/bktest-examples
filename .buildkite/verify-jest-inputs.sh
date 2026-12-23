#!/usr/bin/env bash
set -euo pipefail

scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
source="$scratch/bktest"
git init --quiet "$source"
git -C "$source" fetch --quiet --depth=1 https://github.com/buildkite/bktest.git "${BKTEST_SOURCE_SHA:?Set BKTEST_SOURCE_SHA to the commit to test}"
git -C "$source" checkout --quiet --detach FETCH_HEAD
git -C "$source" log -1 --format='Testing bktest commit %H'
mise exec go@1.27.3 -- go -C "$source" test -v -run '^TestFingerprintJest(Extra)?Globals$' ./internal/runner
mise exec go@1.27.3 -- go -C "$source" build -o "$scratch/bktest-cli" ./cmd/bktest

if [[ -d node_modules/buildkite-test-collector ]]; then
  package=$(npm pack "$source/test-collector-javascript" --pack-destination "$scratch" --silent)
  npm install --no-save --package-lock=false "$scratch/$package"
  printf 'module.exports = () => {}\n' > "$scratch/setup.cjs"
  BUILDKITE_TEST_ENGINE_RECORD_DEPENDENCIES=1 BUILDKITE_TEST_ENGINE_DEPENDENCY_RECORD_DIR="$scratch/records" \
    npx --no-install jest --runInBand --reporters=default --globalSetup="$scratch/setup.cjs" \
      --runtime=buildkite-test-collector/jest/runtime
  node - "$scratch" <<'JS'
const fs = require('node:fs')
const path = require('node:path')
const root = fs.realpathSync(process.argv[2])
const dir = path.join(root, 'records')
const records = fs.readdirSync(dir)
if (!records.length) throw Error('Jest wrote no records')
for (const name of records) {
  const record = JSON.parse(fs.readFileSync(path.join(dir, name), 'utf8'))
  if (!record.files.includes(path.join(root, 'setup.cjs'))) throw Error('Jest record missed global setup')
}
console.log(`Global setup present in all ${records.length} Jest records`)
JS
fi
"$scratch/bktest-cli" "$@"
