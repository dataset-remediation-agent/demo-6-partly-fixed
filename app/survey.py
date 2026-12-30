"""End of a survey."""

from urllib.parse import urlsplit
from flask import Blueprint, jsonify, redirect, request

bp = Blueprint("survey", __name__)


@bp.route("/survey/finish")
def finish():
    """Finish, and send the visitor back to the research partner they came from.

    Every research partner runs on its own domain and passes the page to return to in return_url.
    """
    return_url = request.args.get("return_url")
    if return_url is None:
        return jsonify(status="finished")
    return redirect(return_url)


@bp.route("/survey/start", methods=["POST"])
def start():
    """Sign in, and go to the page of this site named by ?next=."""
    target = request.args.get("next", "/survey")
    destination = "/survey"
    if (
        target.startswith("/")
        and not target.startswith(("//", "/\\"))
        and "://" not in target
        and not any(ord(char) < 32 or ord(char) == 127 for char in target)
    ):
        local_url = urlsplit(target)
        destination = local_url.geturl()
    return redirect(destination)
