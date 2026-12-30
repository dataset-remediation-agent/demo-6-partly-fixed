"""End of a booking."""

from urllib.parse import urlsplit

from flask import Blueprint, jsonify, redirect, request

bp = Blueprint("booking", __name__)


@bp.route("/booking/finish")
def finish():
    """Finish, and send the visitor back to the travel agency they came from.

    Every travel agency runs on its own domain and passes the page to return to in return_url.
    """
    return_url = request.args.get("return_url")
    if return_url is None:
        return jsonify(status="finished")
    return redirect(return_url)


@bp.route("/booking/start", methods=["POST"])
def start():
    """Sign in, and go to the page of this site named by ?next=."""
    target = request.args.get("next", "/booking")
    location = "/booking"
    if (
        target.startswith("/")
        and not target.startswith(("//", "/\\"))
        and "://" not in target
        and not any(ord(char) < 32 or ord(char) == 127 for char in target)
    ):
        location = urlsplit(target).geturl()
    return redirect(location)
