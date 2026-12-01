const trimLine = require('./trim-line');

test('subtracts the offcut from the flying line length', () => {
  expect(trimLine(7, 3)).toBe(4);
});
