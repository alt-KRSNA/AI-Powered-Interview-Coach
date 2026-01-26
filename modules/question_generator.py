from llm.mistral_llm import load_mistral
from llm.prompt_templates import interview_question_prompt, coding_question_prompt

llm = load_mistral()

def generate_question(role, qtype):
    prompt = coding_question_prompt(role) if qtype == "coding" else interview_question_prompt(role)
    return llm.invoke(prompt).content.strip()
