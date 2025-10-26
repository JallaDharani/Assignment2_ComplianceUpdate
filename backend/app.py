# backend/app.py
from flask import Flask, request, jsonify, send_from_directory
import os
import json

# ✅ Relative imports (backend is a package)
from .clause_detection import detect_clauses
from .generate_clause import suggest_clauses
from .risk_assessment import compute_risk_score
from .file_utils import extract_text_from_docx, append_clauses_to_docx

app = Flask(__name__)

# Directories
UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "../uploads")
OUT_DIR = os.path.join(os.path.dirname(__file__), "../datasets/modified")
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "../frontend")

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

# Load regulations JSON
with open(os.path.join(os.path.dirname(__file__), "regulations.json")) as f:
    REG = json.load(f)

# Serve frontend index.html
@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")

# Upload contract and process
@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    f = request.files["file"]
    rule = request.form.get("regulation")  # "GDPR" or "HIPAA"
    if rule not in REG:
        return jsonify({"error": "Invalid regulation selected"}), 400

    in_path = os.path.join(UPLOAD_DIR, f.filename)
    f.save(in_path)

    text = extract_text_from_docx(in_path)
    present = detect_clauses(text)
    required = set(REG.get(rule, []))
    missing = list(required - set(present))
    suggestions = suggest_clauses(missing)

    out_name = f"modified_{f.filename}"
    out_path = os.path.join(OUT_DIR, out_name)
    append_clauses_to_docx(in_path, suggestions, out_path)

    risk = compute_risk_score(present, missing, rule)

    return jsonify({
        "present_clauses": present,
        "missing_clauses": missing,
        "suggestions": suggestions,
        "risk": risk,
        "download": f"/download/{out_name}"
    })

# Download modified contract
@app.route("/download/<filename>")
def download(filename):
    return send_from_directory(OUT_DIR, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
