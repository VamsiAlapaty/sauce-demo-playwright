# Sauce Demo — Playwright (Python)

End-to-end tests for [Sauce Demo](https://www.saucedemo.com/) built with
Python, Playwright, and pytest, using the Page Object Model.

## Coverage
- Login success
- Add item to cart (badge count)
- Full checkout flow

## Structure
- `pages/` — one class per page (`LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`); locators and actions live here
- `test_sauce_pom.py` — tests that read like English

## Run locally
```bash
pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v
```

CI runs the same tests on every push via GitHub Actions.
