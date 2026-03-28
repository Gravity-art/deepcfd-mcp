from fastapi import APIRouter
from app.tools.deepcfd_tool import (
    deepcfd_tool_handler,
    deepcfd_tool_schema
)
from app.core.task_manager import task_manager

router = APIRouter()


TOOLS = {
    "run_deepcfd": {
        "schema": deepcfd_tool_schema,
        "handler": deepcfd_tool_handler
    }
}


@router.get("/tools")
def list_tools():
    return [t["schema"] for t in TOOLS.values()]


@router.post("/tools/{tool_name}")
async def call_tool(tool_name: str, payload: dict):
    tool = TOOLS.get(tool_name)

    if not tool:
        return {"error": "tool not found"}

    return await tool["handler"](payload)


@router.get("/tasks/{task_id}")
def get_task(task_id: str):
    return task_manager.get_task(task_id)