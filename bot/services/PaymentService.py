from uuid import uuid4
from yoomoney import Quickpay, Client
import config
from database import PaymentsRepository
from services import UserService
from config import settings

client = Client(settings.yoo.PAYMENT_TOKEN)

async def create_payment(telegram_id):
    label = uuid4()

    quickpay = Quickpay(
                receiver = settings.yoo.ACCOUNT,
                quickpay_form = "shop",
                targets = "Продление на 1 месяц",
                paymentType = "AC",
                sum = settings.app.DEFAULT_PRICE,
                label = label)
    
    payment = await PaymentsRepository.create_payment(telegram_id, label, settings.app.DEFAULT_EXTENSION_TIME)

    if payment:
        return {
            "payment_url": quickpay.redirected_url,
            "payment_label": label
        }
    
    return False

async def get_payment_status(label):
    payment = await PaymentsRepository.get_payment_by_label(label)
    return payment.worked_off_date

async def process_payment(label):
    payment = await PaymentsRepository.get_payment_by_label(label)
    await UserService.extend_access(payment.telegram_id, payment.extension_time)
    payment.done()
    await PaymentsRepository.update_payment(payment)

async def check_payment(label):
    history = client.operation_history(label = label)
    success = False
    for operation in history.operations:
        if operation.status == "success":
            success = True
    
    return success