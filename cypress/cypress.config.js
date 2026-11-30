const { defineConfig } = require('cypress');

module.exports = defineConfig({
  e2e: {
    supportFile: false,
  },
  reporter: 'buildkite-test-collector/cypress/reporter',
  // The collector expects an object, but Cypress defaults to null.
  reporterOptions: {},
})
