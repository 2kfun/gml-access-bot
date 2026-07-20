from datetime import datetime, timedelta, timezone

import pytest
from services import UserService
from database import UsersRepository
from exceptions import UserAlreadyExists, UserNotFound


async def test_create_user_success():
    tg_id = 1234567890
    await UserService.create_user(tg_id, "Notch")
    user = await UserService.get_user_by_id(tg_id)
    assert user.telegram_id == tg_id
    assert user.mc_name == "Notch"


async def test_create_user_duplicate_telegram_id():
    await UserService.create_user(1234567891, "Notch1")
    with pytest.raises(UserAlreadyExists):
        await UserService.create_user(1234567891, "Notch1")


async def test_create_user_duplicate_mc_name():
    await UserService.create_user(1234567892, "Notch")
    with pytest.raises(UserAlreadyExists):
        await UserService.create_user(1234567893, "Notch")


async def test_get_user_by_id_found():
    await UserService.create_user(11112222, "Notch")
    user = await UserService.get_user_by_id(11112222)
    assert user.telegram_id == 11112222
    assert user.mc_name == "Notch"


async def test_get_user_by_id_not_found():
    with pytest.raises(UserNotFound):
        await UserService.get_user_by_id(99999)


async def test_is_user_exists_true():
    await UserService.create_user(33334444, "Notch")
    assert await UserService.is_user_exists(33334444) is True


async def test_is_user_exists_false():
    assert await UserService.is_user_exists(99999) is False


async def test_ban_by_id_success():
    await UserService.create_user(44445555, "Notch")
    await UserService.ban_by_id(44445555)
    user = await UserService.get_user_by_id(44445555)
    assert user.is_banned is True


async def test_ban_by_id_not_found():
    with pytest.raises(UserNotFound):
        await UserService.ban_by_id(99999)


async def test_extend_access_active():
    await UserService.create_user(55556666, "Notch")
    user = await UserService.get_user_by_id(55556666)
    future = datetime.now(timezone.utc) + timedelta(days=30)
    user.set_expire_date(future)
    await UsersRepository.update_user(user)

    await UserService.extend_access(55556666, 3600)
    user = await UserService.get_user_by_id(55556666)
    assert user.has_active_access()
    assert user.access_expire_date > future


async def test_extend_access_expired():
    await UserService.create_user(66667777, "Notch")
    user = await UserService.get_user_by_id(66667777)
    past = datetime.now(timezone.utc) - timedelta(days=30)
    user.set_expire_date(past)
    await UsersRepository.update_user(user)

    await UserService.extend_access(66667777, 3600)
    user = await UserService.get_user_by_id(66667777)
    assert user.has_active_access()


async def test_extend_access_not_found():
    with pytest.raises(UserNotFound):
        await UserService.extend_access(99999, 3600)
