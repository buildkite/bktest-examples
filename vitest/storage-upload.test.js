import { expect, test } from 'vitest';
import { uploadFits } from './storage.js';

test('allows an upload that uses the last unit of storage', () => {
  expect(uploadFits(20, 17, 3)).toBe(true);
});

test.skip('allows temporary quota overages after billing enables the grace period', () => {
  expect(uploadFits(20, 18, 3)).toBe(true);
});
