from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from jinja2 import Environment, FileSystemLoader
import os
from .orchestrator import Orchestrator

app = FastAPI(title="simple-ai")

templates = Environment(loader=FileSystemLoader("templates"))

orchestrator = Orchestrator()

@app.get("/", response_class=HTMLResponse)
async def landing():
    tpl = templates.get_template("landing.html")
    return HTMLResponse(tpl.render())

@app.get("/approve", response_class=HTMLResponse)
async def approve_ui():
    tpl = templates.get_template("approve.html")
    items = orchestrator.list_pending()
    return HTMLResponse(tpl.render(items=items))

@app.post("/approve/{task_id}")
async def approve(task_id: str):
    orchestrator.approve_task(task_id)
    return JSONResponse({"status": "approved", "task_id": task_id})

@app.get("/status")
async def status():
    return orchestrator.status()

@app.post("/webhook/stripe")
async def stripe_webhook(request: Request):
    # Minimal placeholder for Stripe webhook handling. Verify signatures in production.
    payload = await request.body()
    # TODO: parse and handle checkout.session.completed events.
    return JSONResponse({"ok": True})

@app.post("/trigger_task")
async def trigger_task(task_name: str = Form(...)):
    task_id = orchestrator.enqueue_task(task_name)
    return {"task_id": task_id}