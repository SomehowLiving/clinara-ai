# Setup Guide

This guide walks through running ClinaraAI locally with the FastAPI backend, PostgreSQL database, and React frontend.

## Prerequisites

- Python 3.10 or newer
- Node.js and npm
- PostgreSQL
- Groq API key for the LLM-backed clinical assistant

Create a Groq key from: <https://console.groq.com/keys>

## Install

Clone the repository and enter the project directory:

```bash
git clone https://github.com/somehowliving/clinara-ai.git
cd clinara-ai
```

Create and activate a Python environment:

```bash
python -m venv venv
source venv/bin/activate
```

On Windows:

```powershell
python -m venv venv
.\venv\Scripts\activate
```

Install backend dependencies:

```bash
pip install -r requirements.txt
```

Create a root `.env` file:

```env
GROQ_API_KEY=your_api_key
DATABASE_URL=postgresql://user:password@localhost/healthcare_db
```

Initialize the database:

```bash
python -m backend.init_db
```

Install frontend dependencies:

```bash
cd frontend
npm install
```

## Run

Start the backend from the project root:

```bash
python -m backend.main
```

The API should be available at `http://localhost:8000`.

Start the frontend from `frontend/`:

```bash
npm run dev
```

The app should be available at `http://localhost:5173`.

## Test

From the project root:

```bash
python scripts/system_scripts/test_system.py
pytest
```

## Troubleshooting

- `ModuleNotFoundError`: activate the virtual environment and reinstall `requirements.txt`.
- `npm` cannot find `package.json`: run frontend commands inside `frontend/`.
- Database connection errors: confirm PostgreSQL is running and `DATABASE_URL` matches your local database.
