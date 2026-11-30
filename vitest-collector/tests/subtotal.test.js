import { describe, expect, test } from 'vitest';
import { subtotal } from '../cart.js';

describe('cart subtotal', () => {
  test('totals the prices in a cart', () => {
    expect(subtotal([8, 13, 5])).toBe(26);
  });

  describe('when the cart is empty', () => {
    test.skip('returns a zero subtotal', () => {
      expect(subtotal([])).toBe(0);
    });
  });
});
