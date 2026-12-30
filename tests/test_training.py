"""Tests for training."""

from app.web import app


def test_without_return_url_shows_the_status():
    assert app.test_client().get("/training/finish").get_json() == {"status": "finished"}


def test_start_goes_to_the_page():
    response = app.test_client().post("/training/start?next=/training/list")
    assert response.headers["Location"] == "/training/list"
