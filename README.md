# Career Compass MENA

A simplified full-stack prototype for Career Compass MENA using Flask, React, and PostgreSQL-compatible SQLAlchemy models.

## Tech Stack
- Backend: Flask, SQLAlchemy
- Frontend: React + Vite
- Database: PostgreSQL (SQLite fallback for local dev)

## Backend Setup
1. `cd backend`
2. Create virtualenv and install deps: `pip install -r requirements.txt`
3. Copy environment sample: `cp .env.example .env` (set `DATABASE_URL`, `GEMINI_API_KEY` if needed)
4. Run the server: `python -m app`

## Frontend Setup
1. `cd frontend`
2. `npm install`
3. `npm run dev`

## Key API Endpoints
- `POST /session` create session
- `GET /survey/<section>` fetch questions
- `POST /survey/<section>/answers` submit answers
- `GET /games/definitions` game configs
- `POST /games/<game_id>/results` store game results
- `POST /analysis/run` compute recommendations
- `GET /analysis/results/<session_id>` fetch stored results
- `GET/PUT /admin/careers` admin management (header `X-Admin-Token`)

Gemini integration is stubbed with deterministic output for offline use; set `GEMINI_API_KEY` to enable real integration if wired.
