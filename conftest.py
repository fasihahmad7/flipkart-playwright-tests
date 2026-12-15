import pytest

from pages.home_page import HomePage


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1366, "height": 768},
        "locale": "en-IN",
    }


@pytest.fixture
def home(page):
    """Flipkart home page, opened and with the login popup dismissed."""
    page.set_default_timeout(20_000)
    page.set_default_navigation_timeout(45_000)
    home = HomePage(page)
    home.open()
    home.close_login_popup()
    return home
