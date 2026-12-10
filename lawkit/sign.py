"""Ed25519 signing of the law bundle (separate from the software-release key). The private key is never in git: it comes from the
environment (EXHIBIT_LAW_SIGNING_KEY: the PEM text, set as a GitHub Actions secret) or a file (EXHIBIT_LAW_SIGNING_KEY_FILE). Firms hold only
the public key (keys/law_signing_public.pem here; neurotrom/data/law_signing_public.pem in the product)."""
from __future__ import annotations

import base64
import os
from pathlib import Path


class SigningKeyMissing(Exception):
    pass


def new_key() -> tuple:
    """(private_pem, public_pem) bytes."""
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    k = Ed25519PrivateKey.generate()
    return (k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()),
            k.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo))


def private_key() -> bytes:
    pem = os.environ.get("EXHIBIT_LAW_SIGNING_KEY", "").strip()
    if pem:
        return (pem + "\n").encode()
    f = os.environ.get("EXHIBIT_LAW_SIGNING_KEY_FILE", "").strip()
    if f and Path(f).expanduser().exists():
        return Path(f).expanduser().read_bytes()
    raise SigningKeyMissing("the law signing key is not set (EXHIBIT_LAW_SIGNING_KEY secret or EXHIBIT_LAW_SIGNING_KEY_FILE); "
                            "nothing is published, the previous version stays live")


def sign(data: bytes, private_pem: bytes | None = None) -> str:
    from cryptography.hazmat.primitives import serialization
    k = serialization.load_pem_private_key(private_pem or private_key(), password=None)
    return base64.b64encode(k.sign(data)).decode()


def verify(public_pem: bytes, data: bytes, signature: str) -> bool:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives import serialization
    try:
        serialization.load_pem_public_key(public_pem).verify(base64.b64decode(signature), data)
        return True
    except (InvalidSignature, ValueError, TypeError):
        return False
