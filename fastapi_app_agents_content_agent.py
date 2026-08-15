# content_agent.py
# Drafts landing page copy, newsletter issues, and lead magnets.
import os
import openai
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

def draft_landing(niche, offer):
    prompt = f"Write a short landing page headline, 3 bullets, and a one-paragraph description for a paid newsletter in the niche: {niche}. Offer: {offer}. Keep it conversion-focused."
    if OPENAI_API_KEY:
        resp = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role":"user","content":prompt}],
            max_tokens=400,
        )
        return resp["choices"][0]["message"]["content"]
    return "OpenAI key not configured."