from fastapi import Response, HTTPException, status, Request
from services import AuthService
from pydantic import BaseModel
from config import settings
from exceptions import *
from database import UsersRepository

class AuthRequest(BaseModel):
    Login: str
    Password: str = " "
    Totp: str = None

async def login(data: AuthRequest, response: Response):
    try:
        return await AuthService.login(data.Login, data.Password.upper())
    
    except UserNotFound:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail= {
                "Message": "Пользователь не найден"
            }
        )
        
    except IncorrectTwoFA:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail= {
                "Message": "Неверный логин или пароль"
            }
        )
    except:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
        
async def check_access(uuid: str, request: Request):
    if request.headers.get("Authorization") != settings.app.SECRET_KEY:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN)
    
    user = await UsersRepository.get_user_by_uuid(uuid)
    if not user:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND)
    
    return {
        "is_banned": user.is_banned,
        "expiry_timestamp": user.access_expire_date.timestamp()
    }