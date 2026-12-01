import { expect, test } from 'vitest';
import { ribbonCountLabel } from '../ribbon-order.js';

test('uses the singular label for one prize ribbon', () => {
  expect(ribbonCountLabel(1)).toBe('1 ribbon');
});
