import requests
from crypto_utils import decrypt_file

filename = input(
    "Enter filename: "
)

nonce = bytes.fromhex(
    input("Enter nonce: ")
)

tag = bytes.fromhex(
    input("Enter tag: ")
)

response = requests.get(
    f"http://127.0.0.1:5000/download/{filename}"
)

ciphertext = response.content

plaintext = decrypt_file(
    ciphertext,
    nonce,
    tag
)

with open(
    "downloaded_" + filename,
    "wb"
) as f:

    f.write(plaintext)

print(
    "File Downloaded and Decrypted"
)