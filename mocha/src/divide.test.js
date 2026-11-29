const assert = require('node:assert/strict');
const divide = require('./divide');

describe('divide', () => {
  describe('by a positive divisor', () => {
    it('returns the quotient of six and two', () => {
      assert.equal(divide(6, 2), 3);
    });

    it.skip('keeps the fractional part of a quotient', () => {
      assert.equal(divide(5, 2), 2.5);
    });
  });
});
