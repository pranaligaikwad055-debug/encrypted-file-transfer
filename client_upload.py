import requests
from crypto_utils import encrypt_file

file_path = "test.txt"

with open(file_path, "rb") as f:
    data = f.read()

ciphertext, nonce, tag, hmac_value = encrypt_file(data)

files = {
    "file": ("test.txt.enc", ciphertext)
}

form_data = {
    "filename": "test.txt",
    "nonce": nonce.hex(),
    "tag": tag.hex(),
    "hmac": hmac_value
}

response = requests.post(
    "http://127.0.0.1:5000/upload",
    files=files,
    data=form_data
)

print(response.text)
print("Nonce:", nonce.hex())
print("Tag:", tag.hex())