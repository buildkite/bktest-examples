import { expect, test } from 'vitest';
import { itemCountLabel } from '../cart.js';

test('uses the singular label for one cart item', () => {
  expect(itemCountLabel(1)).toBe('1 item');
});
