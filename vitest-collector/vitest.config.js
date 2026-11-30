import { defineConfig } from 'vitest/config';
import vitest from 'vitest/package.json' with { type: 'json' };

export default defineConfig({
  test: {
    reporters: [
      'default',
      'json',
      ['buildkite-test-collector/vitest/reporter', {
        tags: {
          'test.framework.name': 'vitest',
          'test.framework.version': vitest.version,
        },
      }],
    ],
    outputFile: 'tmp/vitest-results.json',
    includeTaskLocation: true,
  },
});
