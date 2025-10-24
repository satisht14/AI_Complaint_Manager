# app/utils.py
from passlib.context import CryptContext

# --- SWITCHING TO PBKDF2-SHA256 to avoid C-compiler errors ---
# PBKDF2 is a secure, purely Python-based hashing scheme.
pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"], 
    deprecated="auto"
)

def hash_password(password: str) -> str:
    # PBKDF2 does not require the complex truncation logic of bcrypt.
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)