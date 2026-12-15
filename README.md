# Flipkart Playwright tests

Five guest smoke tests for flipkart.com, written with Playwright for Python and pytest.

| # | Test | Checks |
|---|------|--------|
| 1 | Home page | Search box, cart and main categories are visible |
| 2 | Search | Searching "laptop" shows a heading and at least 10 products |
| 3 | Sort | "Price -- Low to High" gives ascending prices |
| 4 | Product page | A product opens in a new tab with its name and price |
| 5 | Guest cart | The cart asks the guest to log in |

## Setup

    pip install -r requirements.txt
    python -m playwright install chromium

## Run

    python -m pytest --headed --slowmo 500    # visible browser, slowed down
    python -m pytest                          # headless
    python -m pytest --headed -k test_03      # a single test

Results are written to `report.html`. Failure screenshots go to `test-results/`.

## Presentation

The demo slides are in [docs/Flipkart_Playwright_Demo.pptx](docs/Flipkart_Playwright_Demo.pptx).

This is an independent demo project and is not affiliated with Flipkart.
