require "opentelemetry/sdk"
require "buildkite/test_collector"

# Configure the test collector to send the test results to Buildkite Test Engine
# See https://buildkite.com/docs/pipelines/configure/tests/test-collection/ruby-collectors
Buildkite::TestCollector.configure(
  hook: :rspec,
  otel_enabled: true,
)
