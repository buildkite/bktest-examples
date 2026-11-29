const assert = require('node:assert/strict');
const sum = require('./sum');

describe('sum', () => {
  it('totals two positive addends', () => {
    assert.equal(sum(1, 2), 3);
  });
});
