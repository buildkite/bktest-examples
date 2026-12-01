import { describe, expect, test } from 'vitest';
import { remainingRackSlots } from './sail-rack.js';

describe('Kite sail drying rack', () => {
  describe('when the rack is overloaded', () => {
    test('reports no free slots for drying sails', () => {
      expect(remainingRackSlots(10, 12)).toBe(0);
    });
  });
});
