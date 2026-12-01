const { test, expect } = require('@playwright/test');

test('reveals when the festival bulletin arrives', async ({ page }) => {
  await page.setContent('<details><summary>Schedule</summary><p>Sent every Friday.</p></details>');
  await page.getByText('Schedule', { exact: true }).click();
  await expect(page.getByText('Sent every Friday.')).toBeVisible();
});
