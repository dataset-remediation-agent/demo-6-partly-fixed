"""HTTP routes of the document store."""

from flask import Flask, jsonify, request

from app.etag import response_etag
from app.store import add_document, connect, get_document

app = Flask(__name__)

_conn = connect()


@app.route("/documents", methods=["POST"])
def create():
    """Store the posted document."""
    return jsonify(fingerprint=add_document(_conn, request.get_json()["content"])), 201


@app.route("/documents/<fingerprint>")
def show(fingerprint):
    """Return the document stored under a fingerprint."""
    content = get_document(_conn, fingerprint)
    if content is None:
        return jsonify(error="not found"), 404
    response = jsonify(content=content)
    response.set_etag(response_etag(content))
    return response
