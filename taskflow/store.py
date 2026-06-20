import json
import os
from datetime import datetime
from pathlib import Path

DATA_FILE = Path.home() / ".taskflow" / "tasks.json"

class TaskStore:
    def __init__(self):
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        if DATA_FILE.exists():
            self.tasks = json.loads(DATA_FILE.read_text())
        else:
            self.tasks = []
        self._next_id = max((t["id"] for t in self.tasks), default=0) + 1

    def _save(self):
        DATA_FILE.write_text(json.dumps(self.tasks, indent=2))

    def add(self, title, priority=3, due=None):
        task = {
            "id": self._next_id,
            "title": title,
            "priority": priority,
            "due": due,
            "done": False,
            "created": datetime.now().isoformat(),
        }
        self.tasks.append(task)
        self._next_id += 1
        self._save()
        return task

    def list(self, show_done=False, sort_by="priority"):
        tasks = self.tasks if show_done else [t for t in self.tasks if not t["done"]]
        key_map = {
            "priority": lambda t: t["priority"],
            "due": lambda t: t.get("due") or "9999",
            "created": lambda t: t["created"],
        }
        return sorted(tasks, key=key_map.get(sort_by, key_map["priority"]))

    def complete(self, task_id):
        for t in self.tasks:
            if t["id"] == task_id:
                t["done"] = True
                self._save()
                return
        raise ValueError(f"Task #{task_id} not found")

    def get_stats(self):
        total = len(self.tasks)
        done = sum(1 for t in self.tasks if t["done"])
        by_priority = {}
        for t in self.tasks:
            if not t["done"]:
                by_priority[f"P{t['priority']}"] = by_priority.get(f"P{t['priority']}", 0) + 1
        return {"total": total, "done": done, "pending": total - done, "by_priority": by_priority}
