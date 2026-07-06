import { expect, test } from "@playwright/test";

test("critical local demo flow remains usable", async ({ page }) => {
  const pageErrors = [];
  page.on("pageerror", (error) => pageErrors.push(error.message));

  const provider = (provider_name, display_name, execution_allowed, source_type = "official_source_stub") => ({
    provider_name, display_name, execution_allowed, source_type,
    requires_license_review:!execution_allowed,
    requires_api_key:false,
    attribution_required:!execution_allowed,
    redistribution_restricted:null,
    notes:execution_allowed ? "Local deterministic development data." : "Disabled pending authorization and terms review.",
  });
  const providers = [
    provider("fixture", "Fixture provider", true, "local_fixture"),
    provider("kap_stub", "KAP adapter stub", false),
    provider("alpha_vantage_stub", "Alpha Vantage adapter stub", false, "licensed_provider_stub"),
    provider("finnhub_stub", "Finnhub adapter stub", false, "licensed_provider_stub"),
  ];
  await page.route("http://127.0.0.1:8000/providers", (route) => route.fulfill({ json:providers }));
  await page.route("http://127.0.0.1:8000/providers/readiness", (route) => route.fulfill({
    json:{executable_providers:["fixture"],next_step:"Authorization and terms review remain pending."},
  }));

  await page.goto("/");
  await page.evaluate(() => localStorage.removeItem("market-impact-radar:watchlist:v1"));
  await page.reload();

  await expect(page.getByText("Market Impact Radar", { exact: true })).toBeVisible();
  await expect(page.getByRole("heading", { name: "Radar" })).toBeVisible();
  await expect(page.getByRole("navigation", { name: "Primary navigation" })).toBeVisible();
  await expect(page.getByText("Using offline fixture data")).toBeVisible();

  await page.keyboard.press("Tab");
  await expect(page.locator(":focus")).toBeVisible();

  const firstRadarCard = page.locator(".news-card").first();
  await firstRadarCard.locator("button.asset-tag").first().click();
  await expect(page.getByText("Asset Detail", { exact: true })).toBeVisible();
  await page.getByRole("button", { name: "← Back" }).click();
  await expect(page.getByRole("heading", { name: "Radar" })).toBeVisible();

  await page.getByRole("button", { name: "Open Watchlist" }).click();
  const bitcoinRow = page.locator(".asset-directory article").filter({ hasText: "Bitcoin" });
  await bitcoinRow.locator(".asset-directory-toggle").click();
  await expect(bitcoinRow.locator(".asset-directory-toggle")).toHaveText("Remove");
  await page.reload();
  await page.getByRole("button", { name: "Open Watchlist" }).click();
  const persistedBitcoinRow = page.locator(".asset-directory article").filter({ hasText: "Bitcoin" });
  await expect(persistedBitcoinRow.locator(".asset-directory-toggle")).toHaveText("Remove");
  await persistedBitcoinRow.locator(".asset-directory-toggle").click();
  await expect(persistedBitcoinRow.locator(".asset-directory-toggle")).toHaveText("Track");

  await page.getByRole("button", { name: "Open Impact Map" }).click();
  await expect(page.getByRole("heading", { name: "Impact Map" })).toBeVisible();
  await page.locator("button.top-asset-open").first().click();
  await expect(page.getByText("Asset Detail", { exact: true })).toBeVisible();
  await page.getByRole("button", { name: "← Back" }).click();
  await expect(page.getByRole("heading", { name: "Impact Map" })).toBeVisible();

  await page.getByRole("button", { name: "Open Watchlist" }).click();
  const garantiRow = page.locator(".asset-directory article").filter({ hasText: "Garanti BBVA" });
  await garantiRow.locator(".asset-directory-toggle").click();
  await page.getByRole("button", { name: "Open Settings" }).click();
  await expect(page.getByRole("heading", { name: "Alert Preview" })).toBeVisible();
  await expect(page.getByText("Preview only · No notifications are sent")).toBeVisible();
  await expect(page.locator(".alert-heading > b")).toContainText("candidates");
  await page.getByRole("button", { name: "Clear preview rules" }).click();
  await expect(page.locator(".alert-heading > b")).toHaveText("0 candidates");
  await expect(page.getByText("Select at least one local rule to calculate preview-only candidates.")).toBeVisible();

  await expect(page.getByRole("heading", { name: "Provider readiness" })).toBeVisible();
  const fixtureCard = page.locator(".provider-list article").filter({ hasText: "Fixture provider" });
  await expect(fixtureCard.getByText("Execution enabled")).toBeVisible();
  for (const name of ["KAP adapter stub", "Alpha Vantage adapter stub", "Finnhub adapter stub"]) {
    const providerCard = page.locator(".provider-list article").filter({ hasText: name });
    await expect(providerCard.getByText("Execution disabled")).toBeVisible();
  }

  expect(pageErrors).toEqual([]);
});