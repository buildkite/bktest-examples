# frozen_string_literal: true

require "opentelemetry/instrumentation/active_record"
require "buildkite/test_collector"

Buildkite::TestCollector.configure(
  hook: :rspec,
  otel_enabled: true,
)
