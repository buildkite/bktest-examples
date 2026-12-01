const assert = require('node:assert/strict');
const tailWeight = require('./tail-weight');

describe('Kite tail weight', () => {
  it('includes both the ribbon and the bows', () => {
    assert.equal(tailWeight(1, 2), 3);
  });
});
