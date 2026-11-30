const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
  reporter: [
    ['line'],
    ['json', { outputFile: 'tmp/playwright-results.json' }],
  ],
});
