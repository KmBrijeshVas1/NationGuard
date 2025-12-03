from flask import Blueprint, render_template, request, jsonify
from app.threat_model import analyze_threat, learn_feedback

main = Blueprint("main", __name__)

@main.route("/", methods=["GET", "POST"])
def index():
    result = None
    input_text = ""
    
    if request.method == "POST":
        input_text = request.form.get("input_text", "")
        if input_text.strip():
            result = analyze_threat(input_text)
            
    return render_template("index.html", result=result, input_text=input_text)

@main.route("/feedback", methods=["POST"])
def feedback():
    data = request.get_json()
    text = data.get("text", "")
    label = data.get("label", "safe")  # safe, suspicious, or threat
    
    if text.strip():
        learn_feedback(text, label)
        return jsonify({
            "status": "success", 
            "message": f"✓ AI learned: '{label}'"
        })
    return jsonify({"status": "error", "message": "No text provided."}), 400

@main.route("/analyze-image", methods=["POST"])
def analyze_image():
    # TODO: Implement OCR
    return "Image analysis not implemented yet.", 501
