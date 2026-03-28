import asyncio
import uuid
from typing import Dict

tasks: Dict[str, dict] = {}


class TaskManager:

    @staticmethod
    def create_task():
        task_id = str(uuid.uuid4())
        tasks[task_id] = {
            "status": "pending",
            "result": None
        }
        return task_id

    @staticmethod
    def update_task(task_id, status, result=None):
        tasks[task_id]["status"] = status
        tasks[task_id]["result"] = result

    @staticmethod
    def get_task(task_id):
        return tasks.get(task_id)


task_manager = TaskManager()