from jinja2 import Template

CONFIRM_INPUT = Template(
"""
Проверьте, правильно ли написан Ваш ник 👉   <code>{{username}}</code>             
""")

USER_EXISTS = "Пользователь с таким ником уже существует 😥. Пожалуйста, введите другой ник"
ACCOUNT_CREATED = (
"""
<b>Отлично! Ваш аккуант создан</b> ✅
Теперь вы можете начать использование бота 🤖
"""
)

TRY_AGAIN = "Введите ник заново"

BUTTON_YES = "✅ Все верно"
BUTTON_NO = "❌ В нике ошибка"