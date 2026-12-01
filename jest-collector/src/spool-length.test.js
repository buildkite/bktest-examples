const spoolLength = require('./spool-length');

describe('Flying line spool', () => {
  describe('with no turns wound', () => {
    test('holds zero meters of line', () => {
      expect(spoolLength(0, 5)).toBe(0);
    });
  });
});
