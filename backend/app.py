from flask import Flask, request, jsonify, send_from_directory
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")
TEXT_FILE = os.path.join(BASE_DIR, "ocr_text.txt")

app = Flask(__name__)

# ---------- LOAD OCR TEXT ----------
if os.path.exists(TEXT_FILE):
    with open(TEXT_FILE, "r", encoding="utf-8") as f:
        chapter_text = f.read().lower()
else:
    chapter_text = ""

print("TEXT LOADED, LENGTH:", len(chapter_text))

# ---------- FRONTEND ----------
@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/script.js")
def script():
    return send_from_directory(FRONTEND_DIR, "script.js")

@app.route("/style.css")
def style():
    return send_from_directory(FRONTEND_DIR, "style.css")

# ---------- Q&A ----------
@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "").lower()

    if not question:
        return jsonify({"answer": "Please ask a question."})

    # 🔹 Normalize text (MOST IMPORTANT)
    text = chapter_text.replace("\n", " ")

    # 🔹 HARD GUARANTEED LOGIC for oligopoly
    if "what is oligopoly" in question or "define oligopoly" in question:
        idx = text.find("oligopoly")
        if idx != -1:
            # take window around keyword
            answer = text[idx: idx + 350]

            # clean
            answer = answer.replace("©", "")
            answer = answer.strip().capitalize()

            return jsonify({"answer": answer})

    return jsonify({
        "answer": "Sorry, answer not found in the chapter."
    })

# ---------- RUN ----------
if __name__ == "__main__":
    print("STARTING FLASK SERVER...")
    app.run(host="127.0.0.1", port=5000, debug=True)
