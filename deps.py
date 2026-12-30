from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import User
from app.security import decode_token
bearer=HTTPBearer(auto_error=False)
def current_user(creds:HTTPAuthorizationCredentials=Depends(bearer),db:Session=Depends(get_db)):
    if not creds: raise HTTPException(401,"يلزم تسجيل الدخول")
    try: data=decode_token(creds.credentials); uid=int(data["sub"])
    except Exception: raise HTTPException(401,"جلسة غير صالحة")
    user=db.get(User,uid)
    if not user or not user.is_active: raise HTTPException(401,"الحساب غير متاح")
    return user
def admin_user(user:User=Depends(current_user)):
    if user.role not in ("admin","owner"): raise HTTPException(403,"هذه العملية للمالك فقط")
    return user
