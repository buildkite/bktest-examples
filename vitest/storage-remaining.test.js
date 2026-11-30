import { describe, expect, test } from 'vitest';
import { remainingStorage } from './storage.js';

describe('Storage quota', () => {
  describe('when usage exceeds the plan limit', () => {
    test('reports zero remaining storage after a downgrade', () => {
      expect(remainingStorage(10, 12)).toBe(0);
    });
  });
});
