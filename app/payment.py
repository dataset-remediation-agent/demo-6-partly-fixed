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
    return redirect(request.args.get("next", "/payment"))
