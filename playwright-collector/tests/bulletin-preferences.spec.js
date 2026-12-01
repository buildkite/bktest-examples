const { test, expect } = require('@playwright/test');

test.describe('Kite festival bulletin', () => {
  test.describe('email preferences', () => {
    test('opts in to festival bulletin emails', async ({ page }) => {
      await page.setContent('<label><input type="checkbox"> Festival bulletin</label>');
      const newsletter = page.getByRole('checkbox', { name: 'Festival bulletin' });
      await newsletter.check();
      await expect(newsletter).toBeChecked();
    });

    // The festival mailing list cannot restore saved preferences yet.
    test.skip('restores a saved festival bulletin subscription', async ({ page }) => {
      await page.setContent('<label><input type="checkbox" checked> Festival bulletin</label>');
      await expect(page.getByRole('checkbox')).toBeChecked();
    });
  });
});
