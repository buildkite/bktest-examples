const { test, expect } = require('@playwright/test');
const { pickupPanel } = require('./pickup');

test('blocks pickup confirmation while the order is being prepared', async ({ page }) => {
  await page.setContent(pickupPanel(false));
  await expect(page.getByRole('button', { name: 'Confirm pickup' })).toBeDisabled();
});

test('offers curbside pickup for a ready order', async ({ page }) => {
  test.skip(true, 'Curbside pickup is disabled until the store pilot starts');
  await page.setContent(pickupPanel(true));
  await expect(page.getByRole('button', { name: 'Request curbside pickup' })).toBeVisible();
});
