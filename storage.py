# storage.py
from dataclasses import dataclass, asdict
from typing import List, Optional

@dataclass
class Task:
    id: int
    task: str
    status: str = "Pending"

class Storage:
    """In-memory storage for tasks. Implements the core CRUD operations used by the GUI."""

    def __init__(self, max_tasks: int = 8):
        self.tasks: List[Task] = []
        self.max_tasks = max_tasks
        self._next_id = 1

    def add_task(self, description: str) -> Task:
        desc = description.strip()
        if not desc:
            raise ValueError("Task description cannot be empty.")
        if len(self.tasks) >= self.max_tasks:
            raise OverflowError(f"Cannot add more than {self.max_tasks} tasks.")
        t = Task(self._next_id, desc)
        self.tasks.append(t)
        self._next_id += 1
        return t

    def get_tasks(self):
        return [asdict(t) for t in self.tasks]

    def find(self, task_id: int) -> Optional[Task]:
        for t in self.tasks:
            if t.id == task_id:
                return t
        return None

    def update_task(self, task_id: int, new_desc: str) -> Task:
        t = self.find(task_id)
        if t is None:
            raise KeyError(f"Task with id {task_id} not found.")
        nd = new_desc.strip()
        if not nd:
            raise ValueError("New description cannot be empty.")
        t.task = nd
        return t

    def mark_done(self, task_id: int) -> Task:
        t = self.find(task_id)
        if t is None:
            raise KeyError(f"Task with id {task_id} not found.")
        t.status = "Done"
        return t

    def delete_task(self, task_id: int) -> Task:
        t = self.find(task_id)
        if t is None:
            raise KeyError(f"Task with id {task_id} not found.")
        self.tasks.remove(t)
        return t


