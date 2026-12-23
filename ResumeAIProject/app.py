
from pathlib import Path
import re

import fitz
import docx
import joblib

from flask import Flask, render_template, request, jsonify
from io import BytesIO

app = Flask(__name__)

MODEL_PATH = Path(__file__).parent / "ai_detector.pkl"
MAX_FILE_SIZE = 5 * 1024 * 1024

app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE

SKILLS = {
    "Python": [r"\bpython\b"],
    "Java": [r"\bjava\b"],
    "C": [r"\bc programming\b", r"\bc language\b"],
    "C++": [r"\bc\+\+\b"],
    "JavaScript": [r"\bjavascript\b"],
    "React": [r"\breact(?:\.js)?\b"],
    "HTML": [r"\bhtml\b"],
    "CSS": [r"\bcss\b"],
    "Flask": [r"\bflask\b"],
    "Django": [r"\bdjango\b"],
    "SQL": [r"\bsql\b"],
    "MySQL": [r"\bmysql\b"],
    "MongoDB": [r"\bmongodb\b"],
    "Machine Learning": [r"\bmachine learning\b"],
    "Deep Learning": [r"\bdeep learning\b"],
    "Artificial Intelligence": [
        r"\bartificial intelligence\b"
    ],
    "Data Analysis": [
        r"\bdata analysis\b",
        r"\bdata analytics\b"
    ],
    "Pandas": [r"\bpandas\b"],
    "NumPy": [r"\bnumpy\b"],
    "Scikit-learn": [
        r"\bscikit.learn\b",
        r"\bsklearn\b"
    ],
    "TensorFlow": [r"\btensorflow\b"],
    "PyTorch": [r"\bpytorch\b"],
    "Git": [r"\bgit\b"],
    "Docker": [r"\bdocker\b"],
    "AWS": [r"\baws\b"],
    "Communication": [r"\bcommunication\b"],
    "Leadership": [r"\bleadership\b"],
    "Problem Solving": [r"\bproblem.solving\b"],
    "Teamwork": [r"\bteamwork\b"]
}


def extract_resume_text(file_bytes, filename):
    extension = Path(filename).suffix.lower()

    if extension == ".pdf":
        with fitz.open(
            stream=file_bytes,
            filetype="pdf"
        ) as pdf:
            return "\n".join(
                page.get_text() for page in pdf
            )

    if extension == ".docx":
        document = docx.Document(BytesIO(file_bytes))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
        ]

        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    paragraphs.append(cell.text)

        return "\n".join(paragraphs)

    raise ValueError("Only PDF and DOCX files are supported.")


def detect_skills(text):
    found = []
    normalized_text = text.lower()

    for skill, patterns in SKILLS.items():
        if any(
            re.search(pattern, normalized_text)
            for pattern in patterns
        ):
            found.append(skill)

    return sorted(found)


def analyze_ai_text(text):
    if not MODEL_PATH.exists():
        return {
            "available": False,
            "message": (
                "AI detector model is not trained yet. "
                "Train it using train_model.py and a "
                "suitable labeled dataset."
            )
        }

    try:
        model = joblib.load(MODEL_PATH)

        if not hasattr(model, "predict_proba"):
            return {
                "available": False,
                "message": "The model does not support probability scores."
            }

        classes = list(model.classes_)

        if "ai" not in classes:
            return {
                "available": False,
                "message": "The model has no AI training class."
            }

        probabilities = model.predict_proba([text])[0]
        ai_index = classes.index("ai")
        ai_score = float(probabilities[ai_index])

        return {
            "available": True,
            "score": round(ai_score * 100, 1),
            "message": (
                "This is a model score, not proof that "
                "the resume was written by AI."
            )
        }

    except Exception:
        app.logger.exception("AI model analysis failed")

        return {
            "available": False,
            "message": (
                "The AI model could not be loaded. "
                "Check the model file and retrain it."
            )
        }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze_resume():
    if "resume" not in request.files:
        return jsonify({
            "error": "Please upload a resume."
        }), 400

    uploaded_file = request.files["resume"]

    if not uploaded_file.filename:
        return jsonify({
            "error": "Please select a file."
        }), 400

    extension = Path(uploaded_file.filename).suffix.lower()

    if extension not in [".pdf", ".docx"]:
        return jsonify({
            "error": "Only PDF and DOCX files are allowed."
        }), 400

    file_bytes = uploaded_file.read()

    if not file_bytes:
        return jsonify({
            "error": "The uploaded file is empty."
        }), 400

    if len(file_bytes) > MAX_FILE_SIZE:
        return jsonify({
            "error": "File size must not exceed 5 MB."
        }), 400

    try:
        text = extract_resume_text(
            file_bytes,
            uploaded_file.filename
        )

        if len(text.strip()) < 100:
            return jsonify({
                "error": (
                    "Not enough readable text was extracted. "
                    "If this is a scanned PDF, OCR is required."
                )
            }), 400

        skills = detect_skills(text)
        ai_result = analyze_ai_text(text)

        return jsonify({
            "success": True,
            "word_count": len(text.split()),
            "skills": skills,
            "skill_count": len(skills),
            "ai_detection": ai_result
        })

    except (ValueError, Exception):
        app.logger.exception("Resume analysis failed")

        return jsonify({
            "error": (
                "Could not read this resume. "
                "Please try another valid PDF or DOCX file."
            )
        }), 400


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "error": "File size must not exceed 5 MB."
    }), 413


if __name__ == "__main__":
    app.run(debug=True)
