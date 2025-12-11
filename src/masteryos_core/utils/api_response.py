from fastapi.responses import JSONResponse
from typing import Optional, Any
from pydantic import BaseModel

def success_response(message: str):
    return JSONResponse(status_code=200, content={
        "status": 1,
        "message": message
    })

def success_response_with_data(message: str, data: dict):
    return JSONResponse(status_code=200, content={
        "status": 1,
        "message": message,
        "data": data
    })

def error_response(message: str):
    return JSONResponse(status_code=500, content={
        "status": 0,
        "message": message
    })

def not_found_response(message: str):
    return JSONResponse(status_code=404, content={
        "status": 0,
        "message": message
    })

def validation_error_response(message: str, data: dict = None):
    return JSONResponse(status_code=400, content={
        "status": 0,
        "message": message,
        "data": data
    })

def validation_error(message: str):
    return JSONResponse(status_code=400, content={
        "status": 0,
        "message": message
    })

def unauthorized_response(message: str):
    return JSONResponse(status_code=401, content={
        "status": 0,
        "message": message
    })

def forbidden_response(message: str):
    return JSONResponse(status_code=403, content={
        "status": 0,
        "message": message
    })

#NOTION exception

class NotionOAuthException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class NotionTokenExchangeException(NotionOAuthException):
    def __init__(self, message: str, status_code: int = 500):
        super().__init__(message, status_code)

class ApiResponse(BaseModel):
    status: int
    message: str
    data: Optional[Any] = None
    access_token: Optional[str] = None
    token_type: Optional[str] = None

    @classmethod
    def success(cls, message: str, data: Optional[Any] = None, access_token: Optional[str] = None):
        return cls(
            status=1,
            message=message,
            data=data,
            access_token=access_token,
            token_type="bearer" if access_token else None
        )

    @classmethod
    def error(cls, message: str):
        return cls(
            status=0,
            message=message
        )