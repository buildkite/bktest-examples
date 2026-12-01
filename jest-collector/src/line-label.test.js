const lineLabel = require('./line-label');

test('capitalizes the material on a line label', () => {
  expect(lineLabel('nylon')).toBe('Nylon');
});
