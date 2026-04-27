# 🚀 Async LLM Request Queue with PostgreSQL

## 📌 Overview

This project implements an **asynchronous job queue for LLM requests** using PostgreSQL as a job store.

It allows you to:

* Queue LLM requests
* Process them asynchronously
* Avoid duplicate processing using `SKIP LOCKED`
* Track job status (pending → running → done/failed)

👉 Useful for scaling AI systems and handling high request volumes.

---

## 🧠 How It Works

1. **Producer**

   * Adds jobs (LLM prompts) to PostgreSQL

2. **Worker**

   * Polls database for pending jobs
   * Locks a job using `FOR UPDATE SKIP LOCKED`
   * Processes LLM request
   * Updates status & result

3. **Database**

   * Stores job state and results

---

## 📂 Project Structure

```bash
async-llm-queue-postgres/
│── worker.py        # Background worker
│── producer.py      # Add jobs
│── db.py            # DB connection
│── schema.sql       # Table schema
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

## 🗄️ Setup PostgreSQL

### Create Database

```sql
CREATE DATABASE llm_db;
```

### Create Table

```bash
psql -U postgres -d llm_db -f schema.sql
```

---

## ▶️ Run Project

### 1. Start Worker

```bash
python worker.py
```

### 2. Add Job

```bash
python producer.py
```

---

## 🧪 Example Job

```python
add_job("Explain vector databases in simple terms")
```

---

## 🧾 Database Schema

```sql
CREATE TABLE llm_jobs (
    id SERIAL PRIMARY KEY,
    prompt TEXT,
    status TEXT DEFAULT 'pending',
    result TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    started_at TIMESTAMP,
    finished_at TIMESTAMP
);
```

---

## 🧠 Real Use Case

If you're building:

* ChatGPT backend
* AI SaaS platform
* Bulk LLM processing system

👉 This system helps:

* Handle thousands of requests
* Process jobs asynchronously
* Avoid duplicate execution
* Improve system reliability

---

## 🛠️ Tech Stack

* Python
* PostgreSQL
* AsyncPG
* OpenAI API
* AsyncIO

---

## 🔥 Future Improvements

* 🔁 Retry mechanism (exponential backoff)
* 🌐 Webhook notification on completion
* ⚡ Priority queue support
* 📊 Monitoring dashboard
* 🔗 Redis + PostgreSQL hybrid queue

---

## 💡 Key Idea

> Use PostgreSQL as a reliable queue
>
> * Async workers
>   = Scalable LLM processing system

---

## 📜 License

MIT License
