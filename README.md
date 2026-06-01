# Encrypted File Transfer & Secure File Storage

## Project Overview

This project implements a secure file transfer and storage system using Python, Flask, and AES-256 encryption. The system allows a client to upload files to a server securely. Before transmission, files are encrypted to ensure confidentiality. The server stores only encrypted files, protecting data from unauthorized access.

The project demonstrates the use of cryptographic techniques, secure file handling, and client-server communication.

---

## Objectives

- Implement secure file transfer between client and server.
- Encrypt files using AES-256 encryption.
- Store files in encrypted format on the server.
- Demonstrate secure key generation and management.
- Protect sensitive information during storage and transmission.

---

## Features

- AES-256 File Encryption
- Secure File Upload
- Encrypted File Storage
- Client-Server Architecture
- Cryptographic Key Generation
- Flask-Based Server
- Protection Against Unauthorized Access

---

## Technologies Used

- Python 3
- Flask
- PyCryptodome
- AES-256 Encryption
- Git
- GitHub

---

## Project Structure

```text
Encrypted-File-Transfer/
│
├── client_upload.py
├── client_download.py
├── server.py
├── crypto_utils.py
├── generate_key.py
├── config.py
├── requirements.txt
├── test.txt
│
├── keys/
│   └── secret.key
│
└── upload/
```

---

## Installation

Install required libraries:

```bash
pip install flask
pip install requests
pip install pycryptodome
```

Or:

```bash
pip install -r requirements.txt
```

---

## Execution Steps

### Step 1: Generate Encryption Key

```bash
python generate_key.py
```

Output:

```text
AES-256 Key Generated Successfully
```

### Step 2: Start Server

```bash
python server.py
```

Output:

```text
Running on http://127.0.0.1:5000
```

### Step 3: Upload File

```bash
python client_upload.py
```

Output:

```text
File Stored Successfully
```

### Step 4: Verify Storage

Check the upload folder:

```text
upload/
└── test.txt.enc
```

The file is stored in encrypted form.

---

## Working Principle

1. Generate a secure AES-256 key.
2. Read the file from the client.
3. Encrypt file contents using AES encryption.
4. Send encrypted data to the Flask server.
5. Store encrypted file on the server.
6. Maintain confidentiality of stored data.

---

## Security Features

### AES-256 Encryption

Files are encrypted before transmission using AES-256, making them unreadable without the correct key.

### Secure Storage

The server stores only encrypted files rather than plaintext data.

### Key Management

Encryption keys are generated separately and used for encryption and decryption operations.

---

## Threat Model

### Unauthorized Access

Attackers attempting to read stored files cannot access original content because files remain encrypted.

### Data Theft

Even if the server storage is compromised, encrypted files cannot be easily interpreted without the encryption key.

### File Tampering

Encryption mechanisms help detect invalid or corrupted encrypted content during decryption.

---

## Sample Output

Input File:

```text
test.txt
```

Output:

```text
File Stored Successfully
```

Stored File:

```text
test.txt.enc
```

---

## Future Enhancements

- HMAC Integrity Verification
- TLS/SSL Secure Communication
- Secure File Download
- Chunk-Based Large File Transfer
- Resume Interrupted Uploads
- User Authentication

---

## Conclusion

The Encrypted File Transfer & Secure File Storage project successfully demonstrates secure file transmission and encrypted storage using Python and AES-256 encryption. The project ensures confidentiality of sensitive information and provides a foundation for advanced secure storage systems.

---

## Author

Pranali Gaikwad

Second Year Computer Science Engineering
