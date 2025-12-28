from datetime import datetime, timezone
from typing import Dict

from app.domain.schemas import TaskIn, TaskOut


class TaskStore:
    def __init__(self) -> None:
        self._items: Dict[int, TaskOut] = {}
        self._next_id = 1

    def create(self, data: TaskIn) -> TaskOut:
        now = datetime.now(timezone.utc)
        task = TaskOut(
            id=self._next_id,
            title=data.title,
            description=data.description,
            status=data.status,
            due_date=data.due_date,
            created_at=now,
            updated_at=now,
        )
        self._items[task.id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> TaskOut:
        task = self._items.get(task_id)
        if not task:
            raise KeyError(task_id)
        return task

    def update(self, task_id: int, data: TaskIn) -> TaskOut:
        task = self.get(task_id)
        fields_set = data.model_fields_set
        if "title" in fields_set:
            task.title = data.title
        if "description" in fields_set:
            task.description = data.description
        if "status" in fields_set:
            task.status = data.status
        if "due_date" in fields_set:
            task.due_date = data.due_date
        task.updated_at = datetime.now(timezone.utc)
        self._items[task_id] = task
        return task

    def delete(self, task_id: int) -> None:
        if task_id not in self._items:
            raise KeyError(task_id)
        del self._items[task_id]


store = TaskStore()
