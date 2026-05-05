"""Simple authentication dependency using HTTP Basic Auth for demonstration."""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
import secrets

security = HTTPBasic()

# In a real application, replace with proper user lookup and password hashing
fake_users_db = {
    "alice": "secret",
    "bob": "password",
}

def get_current_user(credentials: HTTPBasicCredentials = Depends(security)):
    correct_password = fake_users_db.get(credentials.username)
    if not correct_password or not secrets.compare_digest(credentials.password, correct_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username
