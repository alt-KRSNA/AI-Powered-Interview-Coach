def interview_question_prompt(role):
    return f"""
You are a senior technical interviewer.
Ask ONE concise interview question for the role: {role}.
No explanation.
"""

def coding_question_prompt(role):
    return f"""
Ask ONE coding interview question for the role: {role}.
Clearly specify constraints and expectations.
"""

def analysis_prompt(role, question, answer, code=None):
    return f"""
You are a strict technical interviewer.

CRITICAL RULES:
- NEVER generate or improve the candidate's answer.
- Evaluate ONLY the provided answer.
- If answer is empty, NA, or missing → RATING: 0
- If answer is "I don't know" or equivalent → RATING: 2

ROLE: {role}
QUESTION: {question}

CANDIDATE ANSWER:
{answer}

CANDIDATE CODE:
{code}

Respond ONLY in this format:
RATING: <0-10>
FEEDBACK: <brief explanation>
"""
