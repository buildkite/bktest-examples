const multiply = require('./multiply');

describe('multiply', () => {
  describe('with a zero factor', () => {
    test('zeroes the product', () => {
      expect(multiply(5, 0)).toBe(0);
    });
  });
});
