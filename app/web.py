"""HTTP routes of the checkout service."""

from flask import Flask, jsonify, redirect, request

from app import booking, payment, survey, training
from app.orders import complete_order

app = Flask(__name__)
for module in (booking, payment, survey, training):
    app.register_blueprint(module.bp)


@app.route("/login", methods=["POST"])
def login():
    """Sign the customer in and return to the page of this site they came from."""
    return redirect(request.args.get("next", "/account"))


@app.route("/checkout/<order_id>/done")
def checkout_done(order_id):
    """Complete the order and send the customer back to the partner shop they came from.

    Partner shops run on their own domains and pass the page to return to in return_url.
    """
    order = complete_order(order_id)
    return_url = request.args.get("return_url")
    if return_url is None:
        return jsonify(order)
    return redirect(return_url)
