"""ETag of a response."""

import hashlib


def response_etag(body):
    """A tag for the response body, computed again for every response and never saved."""
    return hashlib.md5(body.encode("utf-8")).hexdigest()
