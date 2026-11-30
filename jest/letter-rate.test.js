const { letterRate } = require('./postage');

describe('Letter postage', () => {
  describe('at the standard weight limit', () => {
    test('uses standard postage for a 30-gram letter', () => {
      expect(letterRate(30)).toBe(125);
    });
  });
});
