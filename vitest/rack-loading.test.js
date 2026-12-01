import { expect, test } from 'vitest';
import { sailsFit } from './sail-rack.js';

test('accepts a batch of sails that fills the drying rack', () => {
  expect(sailsFit(20, 17, 3)).toBe(true);
});

// The workshop has not installed the overflow hooks yet.
test.skip('uses an overflow hook when the sail rack is full', () => {
  expect(sailsFit(20, 18, 3)).toBe(true);
});
