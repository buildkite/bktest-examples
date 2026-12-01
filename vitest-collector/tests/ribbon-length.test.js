import { describe, expect, test } from 'vitest';
import { totalRibbonLength } from '../ribbon-order.js';

describe('Kite contest prize ribbons', () => {
  test('totals the lengths of three prize ribbons', () => {
    expect(totalRibbonLength([8, 13, 5])).toBe(26);
  });

  describe('when the contest has no prize ribbons on order', () => {
    // The contest organizer has not approved a reserve ribbon supply.
    test.skip('includes two meters of reserve ribbon', () => {
      expect(totalRibbonLength([])).toBe(2);
    });
  });
});
