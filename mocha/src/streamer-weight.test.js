const assert = require('node:assert/strict');
const streamerWeight = require('./streamer-weight');

describe('Kite tail balance', () => {
  describe('with two equal streamers', () => {
    it('splits the tail weight evenly between the streamers', () => {
      assert.equal(streamerWeight(6, 2), 3);
    });
  });
});
