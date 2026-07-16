"""Tiny Flask app that wraps the FAQ matcher with a chat UI."""

from flask import Flask, jsonify, render_template, request

from matcher import FAQMatcher

app = Flask(__name__)
matcher = FAQMatcher()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"reply": "Type something and I'll take a look!"})

    answer, score, matched_question = matcher.get_response(user_message)
    return jsonify(
        {
            "reply": answer,
            "confidence": round(score, 2),
            "matched_question": matched_question,
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
