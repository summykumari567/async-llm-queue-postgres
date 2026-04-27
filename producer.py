import asyncio
from db import get_pool

async def add_job(prompt):
    pool = await get_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            "INSERT INTO llm_jobs (prompt) VALUES ($1)",
            prompt
        )

if __name__ == "__main__":
    asyncio.run(add_job("Explain RAG in simple terms"))