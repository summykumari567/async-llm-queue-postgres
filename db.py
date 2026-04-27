import asyncpg

async def get_pool():
    return await asyncpg.create_pool(
        user="postgres",
        password="password",
        database="llm_db",
        host="localhost"
    )