"""Flipkart smoke tests. They run as a guest: no login and no orders placed."""
import re

from playwright.sync_api import expect


def test_01_home_page_loads(home):
    """Home page shows the search box, cart and main categories."""
    expect(home.page).to_have_title(re.compile("Online Shopping", re.I))
    expect(home.search_box).to_be_visible()
    expect(home.cart_link).to_be_visible()
    for name in ("Fashion", "Mobiles", "Electronics"):
        expect(home.category(name)).to_be_visible()


def test_02_search_returns_products(home):
    """Searching shows a results heading and a grid of products."""
    results = home.search("laptop")
    expect(results.results_heading).to_contain_text("laptop")
    expect(results.product_links.first).to_be_visible()
    assert results.product_links.count() >= 10


def test_03_sort_by_price_low_to_high(home):
    """Sorting by price puts the cheapest products first."""
    results = home.search("laptop")
    expect(results.product_links.first).to_be_visible()
    results.sort_by("Price -- Low to High")
    expect(results.page).to_have_url(re.compile("sort=price_asc"))
    prices = results.wait_for_ascending_prices()
    print("Prices:", prices)
    assert len(prices) >= 10
    assert prices == sorted(prices)


def test_04_product_details_page(home):
    """Opening a product shows its details page with name and price."""
    results = home.search("laptop")
    product = results.open_first_product()
    expect(product).to_have_url(re.compile(r"/p/itm"))
    expect(product).to_have_title(re.compile(r"Price in India", re.I))
    expect(product.get_by_text(re.compile(r"^₹[\d,]+$")).first).to_be_visible()


def test_05_guest_cart_asks_for_login(home):
    """A guest's cart is empty and prompts them to log in."""
    home.open_cart()
    expect(home.page).to_have_url(re.compile("/viewcart"))
    expect(home.page.get_by_text("Missing Cart items?")).to_be_visible()
    expect(home.page.get_by_text("Login", exact=True).last).to_be_visible()
