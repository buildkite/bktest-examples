#!/usr/bin/env python3
"""Check Test Engine result counts for an examples build."""

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://api.buildkite.com/v2"
PIPELINE = f"{API}/organizations/buildkite/pipelines/bktest-examples"
SUITE = f"{API}/analytics/organizations/buildkite/suites/bktest-examples"
NO_RESULTS = {
    "swift-xcuitest-build", "android-discover", "gradle-jvm-discover",
    "rspec-pool-plan", "jest-pool-plan", "jest-collector-pool-plan",
    "playwright-pool-plan", "playwright-collector-pool-plan",
    "pytest-pool-plan", "pytest-collector-pool-plan", "pytest-persistent-pool-plan",
}
# Workers have no step key so a planner retry can upload the template again.
POOL_WORKERS = {
    ":rspec: RSpec (Test Scheduler pool)": "rspec-pool-workers",
    ":jest: Jest (Test Scheduler pool)": "jest-pool-workers",
    ":jest: Jest (test collector, Test Scheduler pool)": "jest-collector-pool-workers",
    ":playwright: Playwright (Test Scheduler pool)": "playwright-pool-workers",
    ":playwright: Playwright (test collector, Test Scheduler pool)": "playwright-collector-pool-workers",
    ":pytest: pytest (Test Scheduler pool)": "pytest-pool-workers",
    ":pytest: pytest (test collector, Test Scheduler pool)": "pytest-collector-pool-workers",
    ":pytest: pytest (Test Scheduler pool, persistent runner)": "pytest-persistent-pool-workers",
}
API_ERRORS = (OSError, ValueError, KeyError, TypeError)
next_request = 0
retry_deadline = float("inf")


def die(message):
    print(message, file=sys.stderr)
    raise SystemExit(2)


def get(url):
    global next_request
    request = Request(url, headers={
        "Accept": "application/json",
        "Authorization": f"Bearer {os.environ['BUILDKITE_API_TOKEN']}",
        "Buildkite-Version": "2026-08-01",
    })
    while True:
        time.sleep(max(0, next_request - time.monotonic()))
        next_request = time.monotonic() + 1.3  # Below 50 requests/minute.
        try:
            with urlopen(request, timeout=30) as response:
                return json.load(response), response.headers.get("Link", "")
        except HTTPError as error:
            if error.code in (401, 403):
                die(f"AUTH ERROR: HTTP {error.code}; check the token's scopes and access")
            if error.code != 429 and not 500 <= error.code < 600:
                raise
            # Either the organization or the user can be rate limited.
            resets = (float(error.headers[header]) for header in
                      ("RateLimit-Reset", "RateLimit-User-Reset") if header in error.headers)
            delay = max(1.3, max(resets, default=60))
            if time.monotonic() + delay > retry_deadline:
                die(f"API ERROR: HTTP {error.code} retry would exceed --timeout")
            print(f"HTTP {error.code}: retrying in {delay:.1f}s", flush=True)
            next_request = time.monotonic() + delay


def job_ids(build_number):
    jobs = {}
    url = f"{PIPELINE}/builds/{build_number}/jobs?per_page=100&include_retried_jobs=false"
    while url:
        page, _ = get(url)
        for job in page["items"]:
            if job["type"] == "script":
                key = job.get("step_key")
                if key == "verify-results":
                    continue
                if not job.get("started_at") or not job.get("finished_at"):
                    die(f"BUILD INCOMPLETE: {job['name']}: {job.get('state', 'not started')}")
                # The upload job is configured in Buildkite, not in pipeline.yml.
                if key in NO_RESULTS or (not key and job["name"] == ":pipeline:"):
                    continue
                key = key or POOL_WORKERS.get(job["name"])
                if not key:
                    die(f"CONFIG ERROR: step has no key: {job['name']}")
                jobs.setdefault(key, []).append(job["id"])
        url = page["links"].get("next")
    return jobs


def local_fallbacks(build_number, jobs):
    fallbacks = set()
    for key, ids in jobs.items():
        for job_id in ids:
            log, _ = get(f"{PIPELINE}/builds/{build_number}/jobs/{job_id}/log")
            content = log["content"]
            if not content:
                raise ValueError(f"no log content for {key}: job {job_id}")
            if "Using local fallback" in content:
                print(f"FALLBACK: {key}: job {job_id} used a local split")
                fallbacks.add(key)
    return fallbacks


def recorded(build, job_id=None):
    tags = f"build.id:{build['id']}"
    if job_id is not None:
        tags += f",build.job_id:{job_id}"
    url = f"{SUITE}/tests?" + urlencode({
        "tags": tags, "min_timestamp": build["created_at"], "per_page": 100,
    })
    total = Counter()
    while url:
        tests, link = get(url)
        for test in tests:
            total.update(test["executions_count_by_result"])
        next_page = re.search(r'<([^>]+)>; rel="next"', link)
        url = next_page and next_page[1]
    return +total  # Drop zero counts.


def main(argv=None):
    global next_request, retry_deadline
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=int, help="examples build number")
    parser.add_argument("--timeout", type=float, default=600,
                        help="polling budget in seconds (default: 600)")
    parser.add_argument("--interval", type=float, default=60, help="seconds between checks (default: 60)")
    args = parser.parse_args(argv)
    if args.timeout < 0 or args.interval <= 0:
        parser.error("--timeout must be nonnegative and --interval must be positive")
    next_request = 0
    retry_deadline = time.monotonic() + args.timeout
    if not os.environ.get("BUILDKITE_API_TOKEN"):
        die("AUTH ERROR: set BUILDKITE_API_TOKEN to a token with read_builds, read_suites, and read_build_logs")
    expected = {key: +Counter(results) for key, results in
                json.loads(Path(__file__).with_name("expected-results.json").read_text()).items()}

    try:
        build, _ = get(f"{PIPELINE}/builds/{args.build}?exclude_jobs=true&exclude_pipeline=true")
        jobs = job_ids(args.build)
    except API_ERRORS as error:
        die(f"API ERROR: cannot read build {args.build}: {error}")
    unknown = jobs.keys() - expected.keys()
    if unknown:
        die(f"CONFIG ERROR: steps without expectations: {sorted(unknown)}")
    missing = expected.keys() - jobs.keys()
    for key in sorted(missing):
        print(f"NOT RUN: {key}")
    if not jobs:
        die("BUILD INCOMPLETE: no examples to check")
    try:
        fallbacks = local_fallbacks(args.build, jobs)
    except API_ERRORS as error:
        die(f"API ERROR: cannot read example job logs: {error}")
    expected = {key: expected[key] for key in jobs}
    wanted_total = sum(expected.values(), Counter())
    wanted_executions = sum(wanted_total.values())

    started = time.monotonic()
    retry_deadline = started + args.timeout
    while True:
        try:
            total = recorded(build)
            error = None
        except API_ERRORS as err:
            total, error = Counter(), err
        elapsed = time.monotonic() - started
        if (not error and sum(total.values()) >= wanted_executions) or elapsed + args.interval > args.timeout:
            break
        print(f"WAIT {elapsed:.1f}s: build totals expected {dict(wanted_total)}, recorded {dict(total)}", flush=True)
        time.sleep(args.interval)

    if error:
        die(f"API ERROR: {error}")
    counts, pending = {}, list(jobs)
    while True:
        error = None
        for key in pending:
            try:
                counts[key] = sum((recorded(build, job_id) for job_id in jobs[key]), Counter())
            except API_ERRORS as err:
                error = err
        pending = [key for key in pending
                   if key not in counts or sum(counts[key].values()) < sum(expected[key].values())]
        if not pending or time.monotonic() + args.interval > retry_deadline:
            break
        print(f"WAIT: results still deficient for {pending}", flush=True)
        time.sleep(args.interval)
    if error:
        die(f"API ERROR: {error}")
    mismatches = {key for key in expected if counts[key] != expected[key]}
    for key, wanted in expected.items():
        if key in mismatches:
            got = counts[key]
            verdict = "MISSING" if not got else "DUPLICATE" if not (wanted - got) else "MISMATCH"
            print(f"{verdict}: {key}: expected {dict(wanted)}, recorded {dict(got)}")
        elif key not in fallbacks:
            print(f"OK: {key}")
    elapsed = time.monotonic() - started
    unverified = missing | fallbacks | mismatches
    print(f"{'FAIL' if unverified else 'PASS'}: build {args.build}, "
          f"{len(unverified)}/{len(expected) + len(missing)} examples unverified, elapsed {elapsed:.1f}s")
    return 1 if unverified else 0


if __name__ == "__main__":
    sys.exit(main())
