from datetime import datetime, timezone, timedelta

import pytest
from services import PaymentService, UserService
from database import PaymentsRepository
from config import settings


async def test_create_payment_success(existing_user):
    tg_id = existing_user
    result = await PaymentService.create_payment(tg_id)

    assert result is not False
    assert "payment_url" in result
    assert "payment_label" in result
    assert len(result["payment_url"]) > 0

    payment = await PaymentsRepository.get_payment_by_label(result["payment_label"])
    assert payment is not None
    assert payment.telegram_id == tg_id
    assert payment.extension_time == settings.app.DEFAULT_EXTENSION_TIME
    assert payment.worked_off_date is None

async def test_get_payment_status_pending(existing_user):
    result = await PaymentService.create_payment(existing_user)
    status = await PaymentService.get_payment_status(result["payment_label"])
    assert status is None

async def test_get_payment_status_done(existing_user):
    result = await PaymentService.create_payment(existing_user)
    await PaymentService.process_payment(result["payment_label"])
    status = await PaymentService.get_payment_status(result["payment_label"])
    assert status is not None

async def test_process_payment_success(existing_user):
    result = await PaymentService.create_payment(existing_user)
    await PaymentService.process_payment(result["payment_label"])

    payment = await PaymentsRepository.get_payment_by_label(result["payment_label"])
    assert payment.worked_off_date is not None

async def test_process_payment_extends_access(existing_user):
    tg_id = existing_user
    user_before = await UserService.get_user_by_id(tg_id)
    expire_before = user_before.access_expire_date

    result = await PaymentService.create_payment(tg_id)
    await PaymentService.process_payment(result["payment_label"])

    user_after = await UserService.get_user_by_id(tg_id)
    expire_after = user_after.access_expire_date

    expected = settings.app.DEFAULT_EXTENSION_TIME
    actual = (expire_after - expire_before).total_seconds()
    assert abs(actual - expected) < 5

async def test_check_payment_unknown_label_returns_false():
    from uuid import uuid4
    result = await PaymentService.check_payment(uuid4())
    assert result is False