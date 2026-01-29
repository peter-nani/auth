
from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import datetime



class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str
    full_name: Optional[str] = None
    email: str
    disabled: Optional[bool] = False
    is_active: bool = True
    hashed_password: str
    role: str = "user"
    created_at: datetime = Field(default_factory=datetime.utcnow)