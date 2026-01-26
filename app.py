from flask import Flask, render_template, request, redirect, session
from modules.question_generator import generate_question
from modules.answer_analyzer import analyze_answer
from modules.speech_to_text import transcribe_audio
from modules.csv_logger import log_chat_history, finalize_candidate
from config import *
import os

app = Flask(__name__)
app.secret_key = SECRET_KEY

@app.route("/", methods=["GET","POST"])
def login():
    if request.method == "POST":
        session["name"] = request.form["name"]
        session["college"] = request.form["college"]
        session["role"] = request.form["role"]
        session["qno"] = 1
        session["ratings"] = []
        return redirect("/interview")
    return render_template("login.html")

@app.route("/interview", methods=["GET","POST"])
def interview():
    if session["qno"] > TOTAL_QUESTIONS:
        finalize_candidate(
            session["name"],
            session["college"],
            session["role"],
            session["ratings"]
        )
        return render_template("result.html")

    qtype = "coding" if session["qno"] % 2 == 0 else "theory"
    question = generate_question(session["role"], qtype)

    if request.method == "POST":
        answer = request.form.get("answer","").strip()
        code = request.form.get("code","").strip()

        if "audio" in request.files and request.files["audio"].filename:
            answer = transcribe_audio(request.files["audio"])

        normalized = answer.lower()

        if not normalized or normalized in ["na", "n/a"]:
            rating = 0
            feedback = "Candidate did not attempt the question."
        elif normalized in ["i don't know", "dont know", "not sure"]:
            rating = 2
            feedback = "Candidate explicitly stated lack of knowledge."
        else:
            rating, feedback = analyze_answer(
                session["role"], question, answer, code
            )

        session["ratings"].append(rating)

        log_chat_history(
            session["name"], session["college"], session["role"],
            session["qno"], qtype, question, answer, code, rating, feedback
        )

        session["qno"] += 1
        return redirect("/interview")

    return render_template(
        "interview.html",
        question=question,
        qtype=qtype,
        qno=session["qno"]
    )

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(debug=DEBUG)
