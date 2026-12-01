const { test, expect } = require('@playwright/test');
const { kitePickupPanel } = require('./kite-pickup');

test('blocks pickup confirmation while the custom kite is being assembled', async ({ page }) => {
  await page.setContent(kitePickupPanel(false));
  await expect(page.getByRole('button', { name: 'Confirm pickup' })).toBeDisabled();
});

test('offers curbside pickup for a finished custom kite', async ({ page }) => {
  test.skip(true, 'The workshop has not opened its curbside pickup bay');
  await page.setContent(kitePickupPanel(true));
  await expect(page.getByRole('button', { name: 'Request curbside pickup' })).toBeVisible();
});
