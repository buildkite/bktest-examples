const { test, expect } = require('@playwright/test');
const { kitePickupPanel } = require('./kite-pickup');

test.describe('Custom kite pickup', () => {
  test('enables pickup confirmation when the kite reaches the workshop counter', async ({ page }) => {
    await page.setContent(kitePickupPanel(true));
    await expect(page.getByRole('button', { name: 'Confirm pickup' })).toBeEnabled();
  });
});
