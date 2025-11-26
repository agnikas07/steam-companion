# Deployment Guide

## Prerequisites
- GitHub Account
- Render Account (for Backend)
- Vercel Account (for Frontend)
- Neon Account (for Database)
- Steam Web API Key
- CheapShark API (Public)

## 1. Database (Neon)
1. Create a new project in Neon.
2. Copy the **Connection String** (Postgres URL).
3. Ensure it looks like: `postgres://user:pass@ep-xyz.region.aws.neon.tech/neondb?sslmode=require`

## 2. Backend (Render)
1. Connect your GitHub repository to Render.
2. Create a new **Web Service**.
3. **Build Command**: `pip install -r backend/requirements.txt`
4. **Start Command**: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`
5. **Environment Variables**:
   - `DATABASE_URL`: (Paste your Neon connection string)
   - `STEAM_API_KEY`: (Your Steam API Key)
   - `PYTHON_VERSION`: `3.11.0` (Recommended)
6. Deploy!

## 3. Frontend (Vercel)
1. Initialize your React app in `frontend/` (if not done yet).
2. Connect GitHub repo to Vercel.
3. Set **Root Directory** to `frontend`.
4. **Build Command**: `npm run build` (or `vite build`)
5. **Output Directory**: `dist`
6. Deploy!

## 4. Connecting Them
1. Update `backend/main.py` CORS origins with your Vercel URL.
2. Update your Frontend API calls to point to your Render URL.
