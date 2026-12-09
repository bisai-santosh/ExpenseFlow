# from pwdlib import PasswordHash
from argon2 import PasswordHasher

pwd_hasher = PasswordHasher()

# password_hash = PasswordHash.recommended()

def password_hash(password: str) -> str:
    return pwd_hasher.hash(password)


def verify_password(password: str, hashed_password: str):
    try:
        return pwd_hasher.verify(hashed_password, password)
    except Exception:
        return 

        