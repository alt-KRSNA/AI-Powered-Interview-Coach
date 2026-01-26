# AI-Powered Interview Coach

An end-to-end AI interview evaluation system that simulates real technical interviews, asks dynamic questions using an LLM, evaluates candidate responses, and stores structured interview data for human analysis.

---

## Features

- 🔹 Role-based interview questions (Theory + Coding)
- 🔹 LLM-powered evaluation using Mistral (Hugging Face)
- 🔹 Audio answers via Whisper (Speech-to-Text)
- 🔹 Strict hallucination prevention logic
- 🔹 Fair scoring system (0–10)
- 🔹 CSV-based interview logging (no external DB)
- 🔹 Recruiter-friendly candidate summary

---

## Tech Stack

- **Backend:** Flask
- **LLM:** Mistral-7B (Hugging Face)
- **Speech-to-Text:** OpenAI Whisper (local)
- **ML Frameworks:** PyTorch, LangChain
- **Storage:** CSV files (chat history & ratings)
- **Frontend:** Jinja2 (HTML templates)

---

## Project Structure
AI-Powered-Interview-Coach
├── app.py
├── config.py
├── llm/
├── modules/
├── templates/
├── static/
├── data/ # generated at runtime (ignored)
└── README.md