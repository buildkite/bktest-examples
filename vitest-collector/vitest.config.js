import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    reporters: [
      'default',
      'json',
      'buildkite-test-collector/vitest/reporter',
    ],
    outputFile: 'tmp/vitest-results.json',
    includeTaskLocation: true,
  },
});
