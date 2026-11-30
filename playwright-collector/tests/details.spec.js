const { test, expect } = require('@playwright/test');

test('opens the bookstore delivery details', async ({ page }) => {
  await page.setContent('<details><summary>Delivery</summary><p>Ships in two days.</p></details>');
  await page.getByText('Delivery', { exact: true }).click();
  await expect(page.getByText('Ships in two days.')).toBeVisible();
});
