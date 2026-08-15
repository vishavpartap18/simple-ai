import uuid
from rq import Queue
from redis import Redis
import os
from typing import List, Dict
import json

redis_url = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
redis_conn = Redis.from_url(redis_url)
q = Queue(connection=redis_conn)
PENDING_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'pending.json')

# Orchestrator persists pending tasks to data/pending.json so CI or Actions can pre-populate tasks.
class Orchestrator:
    def __init__(self):
        self.pending = {}  # task_id -> dict
        # load from file if present
        try:
            with open(PENDING_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for item in data.get('tasks', []):
                    self.pending[item['task_id']] = {'name': item['name'], 'status': item.get('status', 'queued')}
        except FileNotFoundError:
            pass

    def _persist(self):
        os.makedirs(os.path.dirname(PENDING_FILE), exist_ok=True)
        data = {"tasks": [{"task_id": k, "name": v['name'], "status": v.get('status','queued')} for k, v in self.pending.items()]}
        with open(PENDING_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

    def enqueue_task(self, name: str) -> str:
        task_id = str(uuid.uuid4())
        payload = {"task_id": task_id, "name": name}
        # For demo we enqueue a simple worker function name 'handle_task' in workers.py
        q.enqueue("fastapi_app.workers.handle_task", payload)
        self.pending[task_id] = {"name": name, "status": "queued"}
        self._persist()
        return task_id

    def list_pending(self) -> List[Dict]:
        return [{"task_id": k, **v} for k, v in self.pending.items() if v.get("status") != "done"]

    def approve_task(self, task_id: str):
        if task_id in self.pending:
            self.pending[task_id]["status"] = "approved"
            # In a full system this would trigger the next action in the pipeline.
            self._persist()

    def status(self):
        return {"pending": len(self.pending)}