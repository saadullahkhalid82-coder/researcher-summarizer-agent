# Researcher → Summarizer Agent Workflow

A FastAPI application that accepts a topic from a user, processes it through a two-step LangGraph agent workflow (Researcher → Summarizer), stores the results in MongoDB, and returns a generated summary.

## Features

* FastAPI asynchronous endpoint
* Pydantic request and response validation
* LangGraph-based 2-node workflow
* Researcher agent
* Summarizer agent
* Async MongoDB integration using Motor
* Execution time tracking
* Request and response logging

## Project Structure

```text
app.py
agents.py
database.py
models.py
requirements.txt
README.md
.env.example
```

## Installation

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
MONGO_URI=mongodb://localhost:27017
DATABASE_NAME=agent_db
```

## Run MongoDB

Ensure MongoDB Community Server is running locally.

## Run Application

```bash
uvicorn app:app --reload
```

Application:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoint

### POST /generate-summary

Request:

```json
{
  "topic": "Artificial Intelligence",
  "user_id": "123"
}
```

Response:

```json
{
  "summary": "Artificial Intelligence is an important and growing field with applications across various industries.",
  "execution_time": 2.01
}
```

## MongoDB Logging

Each request is stored in the `agent_logs` collection.

Example document:

```json
{
  "user_id": "123",
  "topic": "Artificial Intelligence",
  "facts": "...",
  "summary": "...",
  "execution_time": 2.01,
  "timestamp": "..."
}
```
