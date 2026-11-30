const { mailingTotal } = require('./postage');

test('charges the heavier rate for each letter in a mailing', () => {
  expect(mailingTotal(3, 31)).toBe(540);
});

test.skip('applies the bulk mailing rate after carrier certification', () => {
  expect(mailingTotal(100, 30)).toBe(10000);
});
