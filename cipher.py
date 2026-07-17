"""Educational symmetric cipher helpers.

This module intentionally implements a simple XOR stream for demonstration only.
Do not use it for production cryptography.
"""

from __future__ import annotations

import base64
from itertools import cycle


def _xor_bytes(data: bytes, key: str) -> bytes:
    if not key:
        raise ValueError("cipher key must not be empty")
    return bytes(byte ^ key_byte for byte, key_byte in zip(data, cycle(key.encode("utf-8"))))


def encrypt(plaintext: str, key: str) -> str:
    """Encrypt text and return a URL-safe base64 payload."""

    encrypted = _xor_bytes(plaintext.encode("utf-8"), key)
    return base64.urlsafe_b64encode(encrypted).decode("ascii")


def decrypt(ciphertext: str, key: str) -> str:
    """Decrypt a URL-safe base64 payload back to text."""

    encrypted = base64.urlsafe_b64decode(ciphertext.encode("ascii"))
    return _xor_bytes(encrypted, key).decode("utf-8")
