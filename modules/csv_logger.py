import csv
import os
from datetime import datetime
from config import CHAT_HISTORY_CSV, CANDIDATE_SUMMARY_CSV

def log_chat_history(name, college, role, qno, qtype, question, answer, code, rating, feedback):
    file_exists = os.path.exists(CHAT_HISTORY_CSV)

    with open(CHAT_HISTORY_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow([
                "timestamp","name","college","role",
                "question_no","type","question",
                "answer","code","rating","feedback"
            ])

        writer.writerow([
            datetime.now(), name, college, role,
            qno, qtype, question, answer, code, rating, feedback
        ])

def finalize_candidate(name, college, role, ratings):
    avg_rating = round(sum(ratings) / len(ratings), 2)

    file_exists = os.path.exists(CANDIDATE_SUMMARY_CSV)

    with open(CANDIDATE_SUMMARY_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp","name","college","role","average_rating"])

        writer.writerow([datetime.now(), name, college, role, avg_rating])
