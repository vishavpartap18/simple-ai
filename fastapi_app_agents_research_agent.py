# research_agent.py
# Finds and evaluates niches using LLMs. This is a template — replace prompts as desired.
import os
import openai

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

def validate_niches(niche_list):
    prompt = f"Evaluate these newsletter niches for monetization potential and ease of launching in 1-2 weeks: {niche_list}\nFor each, give 1-2 sentence rationale and estimated CPM/CAC and suggested price."
    if OPENAI_API_KEY:
        resp = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role":"user","content":prompt}],
            max_tokens=500,
        )
        return resp["choices"][0]["message"]["content"]
    return "OpenAI key not configured."