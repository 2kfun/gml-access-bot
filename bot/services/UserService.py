from models import User
from database import UsersRepository
from sqlalchemy.exc import IntegrityError, NoResultFound
from exceptions import *

async def is_user_exists(tg_id):
    try:
        await get_user_by_id(tg_id)
    except UserNotFound:
        return False
    return True

async def create_user(tg_id, mc_name):
    try:
        user = await UsersRepository.create_user(tg_id, mc_name)
    except IntegrityError:
        raise UserAlreadyExists
    return user
        
async def get_user_by_id(tg_id) -> User:
    try:
        user = await UsersRepository.get_user_by_id(tg_id)
        if not user: raise NoResultFound
    except NoResultFound:
        raise UserNotFound
    
    return user

async def ban_by_id(tg_id):
    user = await get_user_by_id(tg_id)
    user.ban()
    await UsersRepository.update_user(user)

async def extend_access(tg_id, seconds):
    user = await get_user_by_id(tg_id)
    user.extend_access(seconds)
    await UsersRepository.update_user(user)