# app.py
import os
from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from convert import convert_to_pdf  # your conversion logic
from dotenv import load_dotenv
from io import BytesIO

# ------------------- Load env variables -------------------
load_dotenv()
PORT = int(os.getenv("PORT", 5000))

# ------------------- Initialize app ----------------------
app = Flask(__name__)
CORS(app)

# ------------------- Routes -----------------------------
@app.route("/convert", methods=["POST"])
def convert_file():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    try:
        # convert_to_pdf should return (BytesIO, filename.pdf)
        pdf_bytes, pdf_name = convert_to_pdf(file.stream, file.filename)

        # reset pointer to start
        pdf_bytes.seek(0)

        return send_file(
            pdf_bytes,
            download_name=pdf_name,
            as_attachment=True,
            mimetype="application/pdf"
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ------------------- Run server --------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=True)
