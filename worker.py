import asyncio
import asyncpg
import openai
from db import get_pool

openai.api_key = "YOUR_API_KEY"

async def process_job(pool):
    async with pool.acquire() as conn:
        job = await conn.fetchrow("""
            UPDATE llm_jobs
            SET status='running', started_at=NOW()
            WHERE id = (
                SELECT id FROM llm_jobs
                WHERE status='pending'
                ORDER BY created_at
                FOR UPDATE SKIP LOCKED
                LIMIT 1
            )
            RETURNING *
        """)

        if not job:
            return

        try:
            response = openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": job["prompt"]}]
            )

            result = response.choices[0].message.content

            await conn.execute("""
                UPDATE llm_jobs
                SET status='done', result=$1, finished_at=NOW()
                WHERE id=$2
            """, result, job["id"])

        except Exception as e:
            await conn.execute("""
                UPDATE llm_jobs
                SET status='failed', result=$1
                WHERE id=$2
            """, str(e), job["id"])


async def worker_loop():
    pool = await get_pool()
    while True:
        await process_job(pool)
        await asyncio.sleep(1)


if __name__ == "__main__":
    asyncio.run(worker_loop())