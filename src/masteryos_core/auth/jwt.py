from fastapi import Depends, HTTPException, status, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from datetime import datetime
from typing import Optional, Dict, List
from app.core.config import settings
from app.utils.apiresponse_utils import ApiResponse
from app.core.logger import get_logger
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database.deps import get_db

logger = get_logger()

# JWT Configuration
SECRET_KEY = settings.JWT_SECRET_KEY
ALGORITHM = "HS256"

# Create security scheme
security = HTTPBearer(
    scheme_name="Bearer",
    description="Enter your JWT token in the format: Bearer <token>",
    auto_error=True
)

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: AsyncSession = Depends(get_db)):
    try:
        token = credentials.credentials
        
        # Check if token is blacklisted
        query = text("""
            SELECT id FROM growth_operator_token_blacklist 
            WHERE token = :token
        """)
        result = await db.execute(query, {"token": token})
        if result.first():
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token has been revoked. Please log in again.",
            )
        
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=["HS256"])
        email = payload.get("sub")
        role = payload.get("role")
        id = payload.get("id")
        firstname = payload.get("firstname", "")
        lastname = payload.get("lastname", "")
        
        if email is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials",
            )
        return {"email": email, "role": role, "user_id": id, "name": f"{firstname} {lastname}"}
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
        )
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )

def create_access_token(data: dict, expires_delta: Optional[int] = None) -> str:
    """
    Create a new JWT token
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow().timestamp() + expires_delta
    else:
        expire = datetime.utcnow().timestamp() + (60 * 60 * 24)  # 24 hours
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str) -> Dict:
    """
    Verify a JWT token and return its payload
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=ApiResponse.error("Token has expired").dict()
        )
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=ApiResponse.error("Could not validate credentials").dict()
        ) 