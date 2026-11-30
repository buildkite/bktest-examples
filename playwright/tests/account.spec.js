const { test, expect } = require('@playwright/test');

test.describe('bookstore account', () => {
  test.describe('email preferences', () => {
    test('opts in to bookstore emails', async ({ page }) => {
      await page.setContent('<label><input type="checkbox"> New releases</label>');
      const newsletter = page.getByRole('checkbox', { name: 'New releases' });
      await newsletter.check();
      await expect(newsletter).toBeChecked();
    });

    test.skip('restores a saved bookstore subscription', async ({ page }) => {
      await page.setContent('<label><input type="checkbox" checked> New releases</label>');
      await expect(page.getByRole('checkbox')).toBeChecked();
    });
  });
});
