CREATE TABLE llm_jobs (
    id SERIAL PRIMARY KEY,
    prompt TEXT,
    status TEXT DEFAULT 'pending',
    result TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    started_at TIMESTAMP,
    finished_at TIMESTAMP
);