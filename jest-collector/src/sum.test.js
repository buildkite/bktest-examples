const sum = require('./sum');

test('offsets a positive number with a negative one', () => {
  expect(sum(7, -3)).toBe(4);
});
