from llm.mistral_llm import load_mistral
from llm.prompt_templates import analysis_prompt

llm = load_mistral()

def analyze_answer(role, question, answer, code=None):
    prompt = analysis_prompt(role, question, answer, code)
    response = llm.invoke(prompt).content

    try:
        rating_line = response.splitlines()[0]
        rating = int(rating_line.split(":")[1].strip())
    except Exception:
        rating = 5

    return rating, response
