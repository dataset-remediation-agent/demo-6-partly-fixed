# Checkout service

A small Flask service that completes orders for partner shops.

- `POST /login?next=<path>` signs the customer in and returns to a page of this site.
- `GET /checkout/<order>/done?return_url=<url>` completes the order and sends the customer back to the partner shop.

Run the tests: `pip install -r requirements.txt && pytest -q`
