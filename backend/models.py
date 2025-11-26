from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship
from datetime import datetime

class UserBase(SQLModel):
    steam_id: str = Field(index=True, unique=True)
    username: Optional[str] = None
    xp: int = Field(default=0)
    level: int = Field(default=1)
    rpg_class: Optional[str] = None # Ranger, Paladin, Tactician

class User(UserBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    games: List["Game"] = Relationship(back_populates="user")
    lobbies: List["LobbyUser"] = Relationship(back_populates="user")

class GameBase(SQLModel):
    app_id: int
    name: str
    playtime_forever: int # in minutes
    metacritic_score: Optional[int] = None
    genre_tags: Optional[str] = None # Comma-separated tags

class Game(GameBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="user.id")
    user: Optional[User] = Relationship(back_populates="games")

class Lobby(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(index=True, unique=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    users: List["LobbyUser"] = Relationship(back_populates="lobby")

class LobbyUser(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    lobby_id: int = Field(foreign_key="lobby.id")
    user_id: int = Field(foreign_key="user.id")
    
    lobby: Lobby = Relationship(back_populates="users")
    user: User = Relationship(back_populates="lobbies")
