# frozen_string_literal: true

require "opentelemetry/instrumentation/active_record"
require "buildkite/test_collector"

# The test collector initializes the SDK and installs the instrumentation.
Buildkite::TestCollector.configure(
  hook: :rspec,
  otel_enabled: true,
)
