from flask import Flask, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "upload"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload():

    encrypted_data = request.files["file"].read()

    filename = request.form["filename"]

    path = os.path.join(
        UPLOAD_FOLDER,
        filename + ".enc"
    )

    with open(path, "wb") as f:
        f.write(encrypted_data)

    return "File Stored Successfully"

if __name__ == "__main__":
    app.run(debug=True)