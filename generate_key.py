from Crypto.Random import get_random_bytes
import os

os.makedirs("keys", exist_ok=True)

key = get_random_bytes(32)

with open("keys/secret.key", "wb") as f:
    f.write(key)

print("AES-256 Key Generated Successfully")