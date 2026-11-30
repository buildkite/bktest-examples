const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
  testDir: './tests',
  reporter: [
    ['line'],
    ['buildkite-test-collector/playwright/reporter'],
    ['json', { outputFile: 'tmp/playwright-results.json' }]
  ],
});
