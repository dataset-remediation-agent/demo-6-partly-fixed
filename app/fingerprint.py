"""Fingerprints of stored documents."""

import hashlib


def legacy_fingerprint(content):
    """The fingerprint saved in documents.fingerprint.

    Legacy format: existing values are already stored and clients hold them in links,
    so the output must stay the same for the same content.
    """
    return hashlib.md5(content.encode("utf-8")).hexdigest()
