# Saucedemo UI Test Automation

End-to-end UI tests for [saucedemo.com](https://www.saucedemo.com), a demo e-commerce app,
written in **Python** with **Playwright** and **pytest**, using the **Page Object Model**.

This is a learning project built to practice test automation in a structured way:
readable tests, reusable page objects, fixtures for preconditions and both positive
and negative scenarios.

## Tech stack

- Python 3
- [Playwright](https://playwright.dev/python/) (sync API)
- [pytest](https://docs.pytest.org/) with `pytest-playwright`
- [uv](https://docs.astral.sh/uv/) for dependency management

## Project structure

| File | Purpose |
|---|---|
| `login_page.py` | Page object: login page |
| `inventory_page.py` | Page object: product list (add to cart, sort, open cart) |
| `cart_page.py` | Page object: shopping cart |
| `checkout_page.py` | Page objects: checkout steps |
| `conftest.py` | Shared fixtures (`logged_in_page`, `cart_with_two_products`) |
| `test_login.py` | Login tests |
| `test_inventory.py` | Product list tests |
| `test_cart.py` | Cart tests |
| `test_checkout_your_info.py` | Checkout step one tests |
| `test_checkout_overview.py` | Checkout step two tests |

## Design decisions

- **One page = one class.** Locators are defined in `__init__`, user actions are methods.
- **Assertions stay in the tests**, not in page objects, so a test shows what is being verified.
- **Fixtures set up preconditions only** (e.g. a logged-in user, a cart with products),
  never the behaviour under test.
- **Positive and negative scenarios** are covered (e.g. invalid credentials, empty
  checkout fields with their error messages).
- Tests rely on Playwright's **auto-waiting locators and `expect` assertions**
  instead of fixed sleeps.

## Test scope

| Area | Status |
|---|---|
| Login: valid user, invalid credentials, empty fields | ✅ |
| Inventory: sorting, adding a product | ✅ |
| Cart: contents, removing a product, proceeding to checkout | ✅ |
| Checkout step one: valid data, validation errors, cancel | ✅ |
| Checkout step two (overview) | 🚧 in progress |
| Order completion, logout | 🚧 planned |
| Locked-out user | 🚧 planned |

Not planned for now: product details page, `problem_user` and `performance_glitch_user`.

## Getting started

Requirements: Python 3 and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

uv sync                         # install dependencies
uv run playwright install       # download browsers
```

## Running the tests

```bash
uv run pytest                              # all tests, headless
uv run pytest -v                           # verbose, one line per test
uv run pytest --headed --slowmo 500        # watch the browser, slowed down
uv run pytest test_cart.py                 # a single file
uv run pytest -k "checkout"                # tests matching a name
uv run pytest -x                           # stop at first failure
```

## Roadmap

- Complete the test scope above
- Parametrize repeated scenarios (e.g. negative login cases)
- Add API tests
- Run the suite in CI with GitHub Actions