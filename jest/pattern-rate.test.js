const { patternPostage } = require('./pattern-postage');

describe('Kite pattern postage', () => {
  describe('at the standard weight limit', () => {
    test('uses standard postage for a 30-gram pattern envelope', () => {
      expect(patternPostage(30)).toBe(125);
    });
  });
});
