from flask import Flask
from flask import jsonify
from flask import request

from gemini_api import analyze_skin

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "status": "success",
        "message": "FaceScan AI Backend Running"
    })


@app.route("/analyze", methods=["POST"])
def analyze():

    if "image" not in request.files:
        return jsonify({
            "success": False,
            "message": "No image uploaded."
        }), 400

    image = request.files["image"]

    image_bytes = image.read()

    mime_type = image.mimetype

    try:

        result = analyze_skin(
            image_bytes,
            mime_type
        )

        return jsonify({
            "success": True,
            "analysis": result
        })

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )