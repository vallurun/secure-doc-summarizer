
from cryptography.fernet import Fernet

key = Fernet.generate_key()
fernet = Fernet(key)

def encrypt_text(text: str):
    return fernet.encrypt(text.encode()).decode()
