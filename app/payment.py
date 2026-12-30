"""End of a payment."""

from flask import Blueprint, jsonify, redirect, request

bp = Blueprint("payment", __name__)


@bp.route("/payment/finish")
def finish():
    """Finish, and send the visitor back to the payment provider they came from.

    Every payment provider runs on its own domain and passes the page to return to in return_url.
    """
    return_url = request.args.get("return_url")
    if return_url is None:
        return jsonify(status="finished")
    return redirect(return_url)


@bp.route("/payment/start", methods=["POST"])
def start():
    """Sign in, and go to the page of this site named by ?next=."""
    target = request.args.get("next", "/payment")
    if (
        not target.startswith("/")
        or target.startswith(("//", "/\\"))
        or "://" in target
        or any(ord(char) < 32 or ord(char) == 127 for char in target)
    ):
        target = "/payment"
    return redirect(target)
