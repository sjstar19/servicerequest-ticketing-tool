# utils.py - helper utilities (password hashing + verification)
import hashlib
import binascii
import os

def hash_password(password: str) -> str:
    """Generate a salted hash for a password."""
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100000)
    return binascii.hexlify(salt).decode() + ":" + binascii.hexlify(dk).decode()

def verify_password(password: str, hashed: str) -> bool:
    """Verify a password against a salted hash."""
    try:
        salt_hex, dk_hex = hashed.split(":")
        salt = binascii.unhexlify(salt_hex)
        dk = binascii.unhexlify(dk_hex)
        new = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100000)
        return new == dk
    except Exception:
        return False
