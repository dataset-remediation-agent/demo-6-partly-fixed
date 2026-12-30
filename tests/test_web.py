"""Tests for the HTTP routes."""

from app.web import app


def test_checkout_without_return_url_shows_the_order():
    body = app.test_client().get("/checkout/42/done").get_json()
    assert body == {"id": "42", "status": "completed"}


def test_login_returns_to_the_page_the_customer_came_from():
    response = app.test_client().post("/login?next=/cart")
    assert response.status_code == 302
    assert response.headers["Location"] == "/cart"


def test_login_goes_to_the_account_page_by_default():
    assert app.test_client().post("/login").headers["Location"] == "/account"
