# growth_agent.py
# Creates simple outreach lists and draft messages.
import os
import openai
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

def draft_outreach(niche, audience):
    prompt = f"Write 3 short outreach messages to recruit beta subscribers for a paid newsletter targeting {audience} in the niche {niche}. Include a short subject line and 1-2 sentence body."
    if OPENAI_API_KEY:
        resp = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role":"user","content":prompt}],
            max_tokens=300,
        )
        return resp["choices"][0]["message"]["content"]
    return "OpenAI key not configured."