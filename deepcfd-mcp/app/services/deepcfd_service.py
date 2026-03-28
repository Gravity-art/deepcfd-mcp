import asyncio
import httpx
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger()


async def call_deepcfd_api(payload: dict):
    async with httpx.AsyncClient(timeout=settings.TIMEOUT) as client:
        response = await client.post(
            settings.DEEPCFD_API_URL,
            json=payload
        )
        response.raise_for_status()
        return response.json()


async def run_simulation(payload: dict):
    # 模拟耗时任务
    await asyncio.sleep(2)

    # 如果你有真实服务：
    # return await call_deepcfd_api(payload)

    return {
        "pressure": [1, 2, 3],
        "velocity": [0.1, 0.2]
    }