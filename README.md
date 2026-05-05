# README.md
# Package Tour API

This repository contains a simple FastAPI backend and a Vue 3 frontend for managing package tours.

## Backend

- **Framework**: FastAPI
- **Database**: PostgreSQL (SQLAlchemy ORM)
- **Endpoints**:
  - `GET /package_tours/` – List tours
  - `POST /package_tours/` – Create a new tour

## Frontend

- **Framework**: Vue 3 + Vite
- **Components**: `PackageTourCard` displays tour details.
- **API**: Uses Axios to call the backend.

## Running

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn package_tour_api.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```
