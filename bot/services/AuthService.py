import secrets
from database import AuthRepository
from database import UsersRepository
import string
from exceptions import *
from datetime import datetime, timezone, timedelta

async def generate_2fa(id):
    alphabet = string.ascii_uppercase + string.digits
    user = await UsersRepository.get_user_by_id(id)
    
    if not user:
        raise UserNotFound
    
    authCode = await AuthRepository.create_auth_code(user.telegram_id,
                                     code = ''.join(secrets.choice(alphabet) for _ in range(6)),
                                     expire_date = datetime.now(timezone.utc) + timedelta(minutes = 5)
                                     )
    
    return authCode.code