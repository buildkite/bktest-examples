const { test, expect } = require('@playwright/test');

test('identifies the festival bulletin in its heading', async ({ page }) => {
  await page.setContent('<h1>Kite festival bulletin</h1>');
  await expect(page.getByRole('heading')).toHaveText('Kite festival bulletin');
});
