from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import hashlib
import hmac

def load_key():
    return b"12345678901234567890123456789012"

def encrypt_file(data):

    key = load_key()

    nonce = get_random_bytes(12)

    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=nonce
    )

    ciphertext, tag = cipher.encrypt_and_digest(data)

    hmac_value = hmac.new(
        key,
        ciphertext,
        hashlib.sha256
    ).hexdigest()

    return ciphertext, nonce, tag, hmac_value

def decrypt_file(ciphertext, nonce, tag):

    key = load_key()

    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=nonce
    )

    plaintext = cipher.decrypt_and_verify(
        ciphertext,
        tag
    )

    return plaintext