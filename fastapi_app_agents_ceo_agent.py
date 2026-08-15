import os
import openai
from anthropic import Anthropic

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
CLAUDE_API_KEY = os.environ.get("CLAUDE_API_KEY")

if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

class CEOAgent:
    """Simple CEO agent wrapper — uses Claude for strategy (if available) and OpenAI for drafting."""

    def __init__(self):
        pass

    def decide(self, prompt: str) -> str:
        # Use Claude if available, else OpenAI
        if CLAUDE_API_KEY:
            client = Anthropic(api_key=CLAUDE_API_KEY)
            response = client.completions.create(
                model="claude-2.1",
                prompt=prompt,
                max_tokens=500,
            )
            # Anthropic client returns a dict-like response with 'completion' key
            return response.get("completion", "")
        elif OPENAI_API_KEY:
            resp = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role":"user","content":prompt}],
                max_tokens=500,
            )
            return resp["choices"][0]["message"]["content"]
        else:
            return "No LLM keys configured. Set OPENAI_API_KEY or CLAUDE_API_KEY."