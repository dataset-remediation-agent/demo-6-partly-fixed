"""End of a training."""

from urllib.parse import urlsplit

from flask import Blueprint, jsonify, redirect, request

bp = Blueprint("training", __name__)


@bp.route("/training/finish")
def finish():
    """Finish, and send the visitor back to the customer portal they came from.

    Every customer portal runs on its own domain and passes the page to return to in return_url.
    """
    return_url = request.args.get("return_url")
    if return_url is None:
        return jsonify(status="finished")
    return redirect(return_url)


@bp.route("/training/start", methods=["POST"])
def start():
    """Sign in, and go to the page of this site named by ?next=."""
    target = request.args.get("next", "/training")
    if (
        not target.startswith("/")
        or target.startswith(("//", "/\\"))
        or "://" in target
        or any(ord(char) < 32 or ord(char) == 127 for char in target)
    ):
        target = "/training"
    return redirect(urlsplit(target).geturl())
