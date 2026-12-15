import re

from playwright.sync_api import Page

PRICE = re.compile(r"₹(\d{1,3}(?:,\d{2,3})*)")


class SearchPage:
    def __init__(self, page: Page):
        self.page = page
        self.results_heading = page.get_by_text(re.compile(r"Showing .* results for"))
        # Class names are auto-generated, so match product cards by URL pattern.
        # [data-id] limits this to the results grid, not the "top 5" widget below it.
        self.product_links = page.locator("[data-id] a[href*='/p/itm']")

    def sort_by(self, option: str):
        self.page.get_by_text(option, exact=True).click()

    def prices(self) -> list[int]:
        """Selling price of each product card (the first ₹ amount in the card)."""
        matches = (PRICE.search(text) for text in self.product_links.all_inner_texts())
        return [int(m.group(1).replace(",", "")) for m in matches if m]

    def wait_for_ascending_prices(self, timeout_s: int = 10) -> list[int]:
        """Poll while the grid re-renders after sorting; return the last prices seen."""
        for _ in range(timeout_s * 2):
            prices = self.prices()
            if prices and prices == sorted(prices):
                break
            self.page.wait_for_timeout(500)
        return prices

    def open_first_product(self) -> Page:
        """Products open in a new tab; return that tab."""
        with self.page.context.expect_page() as new_tab:
            self.product_links.first.click()
        product = new_tab.value
        product.wait_for_load_state("domcontentloaded")
        return product
