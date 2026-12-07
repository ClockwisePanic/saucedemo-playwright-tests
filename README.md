# Playwright tests for saucedemo.com

UI test automation in Python (Playwright + pytest) using the Page Object Model,
written while learning test automation. Target app: https://www.saucedemo.com

## What is covered

- Login: valid credentials and invalid scenarios (wrong password, empty fields, locked-out user)
- Cart: adding and removing products, cart counter
- Product list: sorting

## Structure

- `login_page.py`, `inventory_page.py`, `cart_page.py`: page objects (locators and actions)
- `conftest.py`: `logged_in_page` fixture (logs in before a test)
- `test_*.py`: tests (assertions live here, not in page objects)

## How to run

```bash
uv sync
uv run playwright install --with-deps chromium
uv run pytest
```

Add `--headed --slowmo 1000` to watch the browser.