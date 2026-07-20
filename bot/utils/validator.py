import re

def validate_username(username: str):
    if len(username) > 16 or len(username) < 3:
        raise ValueError("Ник должен быть длиной от 3 до 16 символов")
    elif not re.match(r"^[a-zA-Z0-9_]+$", username):
        raise ValueError("Ник должен содержать только латинские буквы, цифры и _")
    
    return False