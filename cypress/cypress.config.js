const { defineConfig } = require('cypress');

module.exports = defineConfig({
  e2e: {
    supportFile: false,
  },
  screenshotOnRunFailure: false,
  video: false,
  allowCypressEnv: false,
  // Send results to Test Engine
  reporter: require.resolve("buildkite-test-collector/cypress/reporter"),
  reporterOptions: {
    tags: {
      "test.framework.name": "cypress",
      "test.framework.version": require('cypress/package.json').version,
    },
  },
})
