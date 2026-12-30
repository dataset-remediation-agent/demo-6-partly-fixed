"""End of a booking."""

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
    return redirect(request.args.get("next", "/booking"))
