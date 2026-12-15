from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

from pages.search_page import SearchPage


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        # Flipkart renders a second, read-only copy of the search box; skip it.
        self.search_box = page.locator("input[name='q']:not([readonly])").first
        self.login_popup_close = page.get_by_role("button", name="✕")
        self.cart_link = page.locator("a[href*='/viewcart']").first

    def open(self):
        self.page.goto("/", wait_until="domcontentloaded")

    def close_login_popup(self, timeout: int = 15_000):
        """The popup is not shown on every visit, so its absence is fine."""
        try:
            self.login_popup_close.click(timeout=timeout)
        except PlaywrightTimeoutError:
            pass

    def category(self, name: str):
        return self.page.get_by_role("link", name=name, exact=True).first

    def search(self, term: str) -> SearchPage:
        self.search_box.fill(term)
        self.search_box.press("Enter")
        self.page.wait_for_url("**/search?**", wait_until="domcontentloaded")
        return SearchPage(self.page)

    def open_cart(self):
        try:
            self.cart_link.click(timeout=5_000)
        except PlaywrightTimeoutError:
            # On a slow connection the login popup can appear late and cover the link.
            self.close_login_popup()
            self.cart_link.click()
        self.page.wait_for_url("**/viewcart**", wait_until="domcontentloaded")
