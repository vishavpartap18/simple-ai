# workers.py
# RQ worker functions invoked by the orchestrator. Keep idempotent and safe.
import time
from fastapi_app.agents.ceo_agent import CEOAgent
from fastapi_app.agents.research_agent import validate_niches
from fastapi_app.agents.content_agent import draft_landing
from fastapi_app.agents.growth_agent import draft_outreach

def handle_task(payload):
    """Entry point for queued tasks. payload is expected to be a dict with 'name' and 'task_id'."""
    name = payload.get("name")
    task_id = payload.get("task_id")
    print(f"Worker handling task {task_id}: {name}")
    # Simple demo logic
    if name == "run_research":
        niches = ["Side Hustle AI Prompts", "Micro-SaaS Launch Tips", "Niche Growth Case Studies"]
        result = validate_niches(niches)
        print("Research result:\n", result)
    elif name == "draft_landing":
        content = draft_landing("Side Hustle AI Prompts", "$7/month + $27 Prompt Pack")
        print("Drafted landing content:\n", content)
    elif name == "draft_outreach":
        outreach = draft_outreach("Side Hustle AI Prompts", "solopreneurs and freelancers")
        print("Outreach drafts:\n", outreach)
    else:
        print("Unknown task")
    time.sleep(1)
    return True