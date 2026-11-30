const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
  testDir: './tests',
  reporter: [
    ['line'],
    // Send results to Test Engine
    ['buildkite-test-collector/playwright/reporter', {
      tags: {
        "test.framework.name": "playwright",
        "test.framework.version": require('@playwright/test/package.json').version,
      },
    }],
    // Output results to a JSON file for Buildkite Test Engine Client to read
    ['json', { outputFile: process.env.BUILDKITE_TEST_ENGINE_RESULT_PATH || 'tmp/playwright-results.json' }]
  ],
});
