const capitalize = require('./capitalize');

test('capitalizes the first letter of "kite"', () => {
  expect(capitalize('kite')).toBe('Kite');
});
