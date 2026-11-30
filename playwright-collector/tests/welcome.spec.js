const { test, expect } = require('@playwright/test');

test('shows the bookstore welcome heading', async ({ page }) => {
  await page.setContent('<h1>Welcome to the bookstore</h1>');
  await expect(page.getByRole('heading')).toHaveText('Welcome to the bookstore');
});
