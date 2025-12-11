from flask import Flask, render_template, request, jsonify
import os
from werkzeug.utils import secure_filename
from process_invoice import process_invoice  # Import your existing function

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/")
def index():
    return render_template("index.html")

from flask import jsonify

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    extracted_data = process_invoice(file_path)  # Extracted JSON data

    if not extracted_data:
        return jsonify({"error": "Failed to extract invoice details"}), 500

    return jsonify({"success": True, "data": extracted_data})  # ✅ Send JSON response


if __name__ == "__main__":
    app.run(debug=True)
