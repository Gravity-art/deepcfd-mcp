from pydantic import BaseModel
from typing import Dict, Any, Optional


class CFDInput(BaseModel):
    geometry: str
    reynolds_number: float
    boundary_conditions: Dict[str, Any]


class TaskResponse(BaseModel):
    task_id: str
    status: str


class TaskResult(BaseModel):
    task_id: str
    status: str
    result: Optional[Dict] = None