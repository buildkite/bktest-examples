const { patternMailingTotal } = require('./pattern-postage');

test('charges the heavier rate for each pattern envelope', () => {
  expect(patternMailingTotal(3, 31)).toBe(540);
});

// The carrier has not approved bulk rates for pattern envelopes.
test.skip('applies the bulk rate to 100 pattern envelopes', () => {
  expect(patternMailingTotal(100, 30)).toBe(10000);
});
