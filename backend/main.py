from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select
from .database import create_db_and_tables, get_session
from .models import User, Game, Lobby, LobbyUser
from typing import List
import os

app = FastAPI(title="Steam Companion App API")

# CORS Configuration for Vercel
origins = [
    "http://localhost:3000",
    "https://steam-companion-app.vercel.app", # Example Vercel domain
    "*" # Allow all for development/scaffolding phase
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/")
def read_root():
    return {"message": "Steam Companion App API is running"}

# --- Module 1: Backlog RPG ---
@app.get("/api/rpg/profile/{steam_id}")
def get_rpg_profile(steam_id: str, session: Session = Depends(get_session)):
    # Placeholder logic
    user = session.exec(select(User).where(User.steam_id == steam_id)).first()
    if not user:
        # In a real app, we'd fetch from Steam API here and create the user
        return {"message": "User not found, would fetch from Steam API"}
    return user

# --- Module 2: Gaming Galaxy ---
@app.get("/api/galaxy/nodes/{steam_id}")
def get_galaxy_nodes(steam_id: str):
    # Placeholder for 3D visualization data
    return {"nodes": [], "links": []}

# --- Module 3: Gamer Resume ---
@app.get("/api/resume/{steam_id}")
def get_gamer_resume(steam_id: str):
    # Placeholder for resume generation
    return {"skills": {}, "experience": []}

# --- Module 4: Co-op Venn Diagram ---
@app.post("/api/lobby/create")
def create_lobby(session: Session = Depends(get_session)):
    import random, string
    code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    lobby = Lobby(code=code)
    session.add(lobby)
    session.commit()
    session.refresh(lobby)
    return {"code": code, "lobby_id": lobby.id}

@app.post("/api/lobby/join/{code}/{steam_id}")
def join_lobby(code: str, steam_id: str, session: Session = Depends(get_session)):
    lobby = session.exec(select(Lobby).where(Lobby.code == code)).first()
    if not lobby:
        raise HTTPException(status_code=404, detail="Lobby not found")
    # Logic to add user to lobby would go here
    return {"message": f"Joined lobby {code}"}

# --- Module 5: Gift Sniper ---
@app.get("/api/deals/sniper/{steam_id}")
def get_deals(steam_id: str):
    # Placeholder for CheapShark integration
    return {"deals": []}
