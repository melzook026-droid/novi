from datetime import datetime, timedelta, timezone
from jose import jwt
from passlib.context import CryptContext
from app.config import settings
pwd=CryptContext(schemes=["bcrypt"],deprecated="auto")
def hash_password(p): return pwd.hash(p)
def verify_password(p,h): return pwd.verify(p,h)
def make_access(user_id,role):
    exp=datetime.now(timezone.utc)+timedelta(minutes=settings.access_token_minutes)
    return jwt.encode({"sub":str(user_id),"role":role,"exp":exp},settings.jwt_secret,algorithm=settings.jwt_algorithm)
def decode_token(token): return jwt.decode(token,settings.jwt_secret,algorithms=[settings.jwt_algorithm])
