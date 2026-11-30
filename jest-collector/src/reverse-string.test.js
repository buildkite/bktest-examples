const reverseString = require('./reverse-string');

describe('reverseString', () => {
  test('reverses "buildkite" to "etikdliub"', () => {
    expect(reverseString('buildkite')).toBe('etikdliub');
  });

  test.skip('keeps an empty string unchanged when reversed', () => {
    expect(reverseString('')).toBe('');
  });
});
