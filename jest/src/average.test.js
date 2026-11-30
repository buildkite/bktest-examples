const average = require('./average');

test('averages three test durations', () => {
  expect(average([2, 4, 9])).toBe(5);
});
