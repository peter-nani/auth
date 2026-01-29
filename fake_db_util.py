from typing import Dict
from models import User
from sqlmodel import select
from db import SessionDep

# Function to get users in your specified format
def get_users_dict(db: SessionDep) -> Dict[str, dict]:
    """
    Pull all user records from the database and return them in the format:
    {
        "username": {
            "username": "value",
            "full_name": "value",
            "email": "value",
            "hashed_password": "value",
            "disabled": bool
        }
    }
    """
    users = db.exec(select(User)).all()
    
    users_dict = {}
    for user in users:
        users_dict[user.username] = {
            "username": user.username,
            "full_name": user.full_name,
            "email": user.email,
            "hashed_password": user.hashed_password,
            "disabled": user.disabled
        }
    
    return users_dict