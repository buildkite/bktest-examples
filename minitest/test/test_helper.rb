require "minitest/autorun"
require "buildkite/test_collector"

Buildkite::TestCollector.configure(hook: :minitest)
