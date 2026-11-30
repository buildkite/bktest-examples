const { test, expect } = require('@playwright/test');
const { pickupPanel } = require('./pickup');

test.describe('Order pickup panel', () => {
  test('enables confirmation when the order reaches the counter', async ({ page }) => {
    await page.setContent(pickupPanel(true));
    await expect(page.getByRole('button', { name: 'Confirm pickup' })).toBeEnabled();
  });
});
