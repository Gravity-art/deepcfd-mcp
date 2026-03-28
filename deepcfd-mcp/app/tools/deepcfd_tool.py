from app.services.deepcfd_service import run_simulation
from app.core.task_manager import task_manager
from app.models.schema import CFDInput
import asyncio


deepcfd_tool_schema = {
    "name": "run_deepcfd",
    "description": "Run CFD simulation asynchronously",
    "input_schema": {
        "type": "object",
        "properties": {
            "geometry": {"type": "string"},
            "reynolds_number": {"type": "number"},
            "boundary_conditions": {"type": "object"},
        },
        "required": ["geometry", "reynolds_number"]
    }
}


async def background_task(task_id, payload):
    task_manager.update_task(task_id, "running")

    try:
        result = await run_simulation(payload)
        task_manager.update_task(task_id, "completed", result)

    except Exception as e:
        task_manager.update_task(task_id, "failed", {"error": str(e)})


async def deepcfd_tool_handler(input_data: dict):
    validated = CFDInput(**input_data)

    task_id = task_manager.create_task()

    asyncio.create_task(
        background_task(task_id, validated.dict())
    )

    return {
        "task_id": task_id,
        "status": "submitted"
    }