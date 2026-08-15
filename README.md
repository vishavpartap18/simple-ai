# simple-ai

A minimal scaffold for an AI-run newsletter MVP (Python / FastAPI) — multi-agent architecture with an orchestrator (CEO) and worker agents (research, content, growth, devops, QA). Designed to use Claude + OpenAI for strategy & content, Stripe for payments, and SendGrid for email.

This repo is bootstrapped by the assistant. It intentionally contains no secrets. Add your API keys and Stripe details to environment variables or GitHub Secrets before running.

Quick start
1. Create a Python 3.10+ virtualenv and install dependencies:

   pip install -r requirements.txt

2. Copy .env.example to .env and fill in your keys:
   - OPENAI_API_KEY
   - CLAUDE_API_KEY
   - STRIPE_SECRET_KEY
   - SENDGRID_API_KEY
   - WEBHOOK_SECRET

3. Start Redis (docker-compose up) and run the web + worker:
   docker-compose up --build

4. Visit the landing page at http://localhost:8000 and the approval dashboard at /approve

Files included
- fastapi_app/: FastAPI service, agents, orchestrator, worker
- templates/: landing page and email templates
- docker-compose.yml: Redis + web + worker
- .github/: CI workflow skeleton

Notes
- This scaffold is intentionally minimal. Replace the agent prompt templates with your preferred Claude/OpenAI prompts and tune usage to control cost.
- By default, the system will only queue revenue-impacting actions for human approval. The approval UI is minimal and intended for quick one-click approvals.
