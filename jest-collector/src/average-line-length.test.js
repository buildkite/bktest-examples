const averageLineLength = require('./average-line-length');

test('averages the lengths of three flying lines', () => {
  expect(averageLineLength([20, 40, 90])).toBe(50);
});
