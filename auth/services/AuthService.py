from database import AuthRepository
from database import UsersRepository
from exceptions import *
from .BotService import notify_auth

async def login(login: str, twofa: str):
    user = await UsersRepository.get_user_by_mcname(login)
    if not user:
        raise UserNotFound
    
    auth_code = await AuthRepository.get_active_auth_code(user.telegram_id)
    if not auth_code or twofa != auth_code.code:
        raise IncorrectTwoFA
    
    auth_code.mark_as_used()
    await AuthRepository.update_code(auth_code)
    await notify_auth(user.telegram_id)
    
    return {
            "Login": login,
            "UserUuid": user.uuid,
            "Message": "Успешная авторизация"
        }