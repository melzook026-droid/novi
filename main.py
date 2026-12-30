from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import select, desc, func
from datetime import datetime, timezone
from app.config import settings
from app.db import Base, engine, get_db
from app.models import User, Resource, Post, Message, WalletTransaction, Notification, Setting, Follow
from app.schemas import *
from app.security import hash_password, verify_password, make_access
from app.deps import current_user, admin_user
app=FastAPI(title=settings.app_name,version="1.0.0",description="NOVIX social entertainment platform API")
app.add_middleware(CORSMiddleware,allow_origins=[x.strip() for x in settings.cors_origins.split(",")],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
@app.on_event("startup")
def startup(): Base.metadata.create_all(bind=engine)
@app.get("/health")
def health(): return {"status":"ok","service":"NOVIX API"}
@app.post("/api/v1/auth/register",response_model=UserOut, status_code=201)
def register(data:Register,db:Session=Depends(get_db)):
    if db.scalar(select(User).where((User.username==data.username)|(User.email==data.email if data.email else False)|(User.phone==data.phone if data.phone else False))):
        raise HTTPException(409,"اسم المستخدم أو وسيلة التواصل مستخدمة")
    u=User(username=data.username,email=data.email,phone=data.phone,password_hash=hash_password(data.password),display_name=data.display_name)
    db.add(u);db.commit();db.refresh(u);return u
@app.post("/api/v1/auth/login")
def login(data:Login,db:Session=Depends(get_db)):
    u=db.scalar(select(User).where((User.username==data.identifier)|(User.email==data.identifier)|(User.phone==data.identifier)))
    if not u or not verify_password(data.password,u.password_hash): raise HTTPException(401,"بيانات الدخول غير صحيحة")
    if not u.is_active: raise HTTPException(403,"الحساب موقوف")
    return {"access_token":make_access(u.id,u.role),"token_type":"bearer","user":UserOut.model_validate(u)}
@app.get("/api/v1/me",response_model=UserOut)
def me(u:User=Depends(current_user)): return u
@app.patch("/api/v1/me",response_model=UserOut)
def update_me(data:dict,u:User=Depends(current_user),db:Session=Depends(get_db)):
    allowed={"display_name","bio","avatar_url","cover_url"}
    for k,v in data.items():
        if k in allowed: setattr(u,k,v)
    db.commit();db.refresh(u);return u
@app.get("/api/v1/users/{user_id}",response_model=UserOut)
def profile(user_id:int,db:Session=Depends(get_db)):
    u=db.get(User,user_id)
    if not u: raise HTTPException(404,"المستخدم غير موجود")
    return u
@app.post("/api/v1/users/{user_id}/follow")
def follow(user_id:int,u:User=Depends(current_user),db:Session=Depends(get_db)):
    if user_id==u.id: raise HTTPException(400,"لا يمكنك متابعة نفسك")
    if not db.get(User,user_id): raise HTTPException(404,"المستخدم غير موجود")
    if db.scalar(select(Follow).where(Follow.follower_id==u.id,Follow.followed_id==user_id)): return {"following":True}
    db.add(Follow(follower_id=u.id,followed_id=user_id));db.commit();return {"following":True}
@app.delete("/api/v1/users/{user_id}/follow")
def unfollow(user_id:int,u:User=Depends(current_user),db:Session=Depends(get_db)):
    f=db.scalar(select(Follow).where(Follow.follower_id==u.id,Follow.followed_id==user_id))
    if f: db.delete(f);db.commit()
    return {"following":False}
@app.post("/api/v1/posts",status_code=201)
def create_post(data:PostIn,u:User=Depends(current_user),db:Session=Depends(get_db)):
    p=Post(user_id=u.id,body=data.body,media=data.media,visibility=data.visibility);db.add(p);db.commit();db.refresh(p);return {"id":p.id,"user_id":p.user_id,"body":p.body,"media":p.media,"created_at":p.created_at}
@app.get("/api/v1/posts")
def feed(limit:int=Query(30,le=100),offset:int=0,db:Session=Depends(get_db)):
    rows=db.scalars(select(Post).where(Post.visibility=="public").order_by(desc(Post.created_at)).offset(offset).limit(limit)).all()
    return [{"id":p.id,"user_id":p.user_id,"body":p.body,"media":p.media,"created_at":p.created_at} for p in rows]
@app.post("/api/v1/messages",status_code=201)
def send_message(data:MessageIn,u:User=Depends(current_user),db:Session=Depends(get_db)):
    m=Message(sender_id=u.id,conversation_id=data.conversation_id,body=data.body,media_url=data.media_url);db.add(m);db.commit();db.refresh(m)
    return {"id":m.id,"sender_id":m.sender_id,"conversation_id":m.conversation_id,"body":m.body,"media_url":m.media_url,"created_at":m.created_at}
@app.get("/api/v1/messages/{conversation_id}")
def get_messages(conversation_id:str,limit:int=Query(50,le=100),u:User=Depends(current_user),db:Session=Depends(get_db)):
    rows=db.scalars(select(Message).where(Message.conversation_id==conversation_id).order_by(desc(Message.created_at)).limit(limit)).all()
    return [{"id":m.id,"sender_id":m.sender_id,"body":m.body,"media_url":m.media_url,"created_at":m.created_at} for m in reversed(rows)]
@app.get("/api/v1/resources/{kind}")
def list_resources(kind:str,limit:int=Query(40,le=100),offset:int=0,db:Session=Depends(get_db)):
    rows=db.scalars(select(Resource).where(Resource.kind==kind,Resource.status=="active").order_by(desc(Resource.created_at)).offset(offset).limit(limit)).all()
    return [{"id":r.id,"kind":r.kind,"title":r.title,"description":r.description,"payload":r.payload} for r in rows]
@app.get("/api/v1/resources/{kind}/{resource_id}")
def resource_detail(kind:str,resource_id:int,db:Session=Depends(get_db)):
    r=db.get(Resource,resource_id)
    if not r or r.kind!=kind or r.status!="active": raise HTTPException(404,"العنصر غير موجود")
    return {"id":r.id,"kind":r.kind,"title":r.title,"description":r.description,"payload":r.payload}
@app.post("/api/v1/wallet/withdrawals",status_code=201)
def withdraw(data:WalletRequest,u:User=Depends(current_user),db:Session=Depends(get_db)):
    # Coins are internal app credits. Real-money payouts require a separately audited payment provider.
    if data.amount>u.coins: raise HTTPException(400,"الرصيد غير كافٍ")
    u.coins-=data.amount
    tx=WalletTransaction(user_id=u.id,kind="withdrawal",amount=data.amount,status="pending",metadata_json={"method":data.method,"destination":data.destination})
    db.add(tx);db.commit();db.refresh(tx);return {"id":tx.id,"status":tx.status,"amount":tx.amount}
@app.get("/api/v1/wallet")
def wallet(u:User=Depends(current_user),db:Session=Depends(get_db)):
    txs=db.scalars(select(WalletTransaction).where(WalletTransaction.user_id==u.id).order_by(desc(WalletTransaction.created_at)).limit(50)).all()
    return {"coins":u.coins,"transactions":[{"id":t.id,"kind":t.kind,"amount":t.amount,"status":t.status,"created_at":t.created_at} for t in txs]}
@app.get("/api/v1/notifications")
def notifications(u:User=Depends(current_user),db:Session=Depends(get_db)):
    rows=db.scalars(select(Notification).where(Notification.user_id==u.id).order_by(desc(Notification.created_at)).limit(100)).all()
    return [{"id":n.id,"title":n.title,"body":n.body,"category":n.category,"read":n.read,"created_at":n.created_at} for n in rows]
@app.post("/api/v1/notifications/{notification_id}/read")
def read_notification(notification_id:int,u:User=Depends(current_user),db:Session=Depends(get_db)):
    n=db.get(Notification,notification_id)
    if not n or n.user_id!=u.id: raise HTTPException(404,"الإشعار غير موجود")
    n.read=True;db.commit();return {"read":True}
# Independent owner dashboard API: role-guarded, no admin UI bundled here.
@app.get("/api/v1/admin/overview")
def admin_overview(_:User=Depends(admin_user),db:Session=Depends(get_db)):
    return {"users":db.scalar(select(func.count(User.id))),"posts":db.scalar(select(func.count(Post.id))),"resources":db.scalar(select(func.count(Resource.id))),"pending_withdrawals":db.scalar(select(func.count(WalletTransaction.id)).where(WalletTransaction.status=="pending"))}
@app.get("/api/v1/admin/users")
def admin_users(q:str="",limit:int=Query(50,le=200),_:User=Depends(admin_user),db:Session=Depends(get_db)):
    stmt=select(User).order_by(desc(User.created_at)).limit(limit)
    if q: stmt=select(User).where((User.username.contains(q))|(User.display_name.contains(q))|(User.email.contains(q))).limit(limit)
    return [{"id":x.id,"username":x.username,"display_name":x.display_name,"role":x.role,"is_active":x.is_active,"coins":x.coins,"created_at":x.created_at} for x in db.scalars(stmt).all()]
@app.patch("/api/v1/admin/users/{user_id}")
def admin_update_user(user_id:int,data:dict,_:User=Depends(admin_user),db:Session=Depends(get_db)):
    u=db.get(User,user_id)
    if not u: raise HTTPException(404,"المستخدم غير موجود")
    for k in ("role","is_active","is_verified","coins","vip_tier"):
        if k in data: setattr(u,k,data[k])
    db.commit();return {"updated":True}
@app.post("/api/v1/admin/resources",status_code=201)
def admin_create_resource(data:ResourceIn,u:User=Depends(admin_user),db:Session=Depends(get_db)):
    r=Resource(kind=data.kind,owner_id=u.id,title=data.title,description=data.description,payload=data.payload,status=data.status);db.add(r);db.commit();db.refresh(r);return {"id":r.id}
@app.patch("/api/v1/admin/resources/{resource_id}")
def admin_update_resource(resource_id:int,data:dict,_:User=Depends(admin_user),db:Session=Depends(get_db)):
    r=db.get(Resource,resource_id)
    if not r: raise HTTPException(404,"العنصر غير موجود")
    for k in ("title","description","payload","status"):
        if k in data: setattr(r,k,data[k])
    db.commit();return {"updated":True}
@app.delete("/api/v1/admin/resources/{resource_id}")
def admin_delete_resource(resource_id:int,_:User=Depends(admin_user),db:Session=Depends(get_db)):
    r=db.get(Resource,resource_id)
    if not r: raise HTTPException(404,"العنصر غير موجود")
    r.status="deleted";db.commit();return {"deleted":True}
@app.post("/api/v1/admin/announcements")
def admin_announcement(data:AdminNotice,_:User=Depends(admin_user),db:Session=Depends(get_db)):
    users=db.scalars(select(User).where(User.is_active==True)).all()
    db.add_all([Notification(user_id=x.id,title=data.title,body=data.body,category=data.category) for x in users]);db.commit()
    return {"sent_to":len(users)}
@app.get("/api/v1/admin/withdrawals")
def admin_withdrawals(status:str="pending",_:User=Depends(admin_user),db:Session=Depends(get_db)):
    rows=db.scalars(select(WalletTransaction).where(WalletTransaction.kind=="withdrawal",WalletTransaction.status==status).order_by(desc(WalletTransaction.created_at))).all()
    return [{"id":x.id,"user_id":x.user_id,"amount":x.amount,"status":x.status,"details":x.metadata_json} for x in rows]
@app.patch("/api/v1/admin/withdrawals/{tx_id}")
def admin_review_withdrawal(tx_id:int,data:dict,_:User=Depends(admin_user),db:Session=Depends(get_db)):
    tx=db.get(WalletTransaction,tx_id)
    if not tx or tx.kind!="withdrawal": raise HTTPException(404,"الطلب غير موجود")
    status=data.get("status")
    if status not in ("approved","rejected"): raise HTTPException(400,"حالة غير صالحة")
    tx.status=status
    if status=="rejected":
        u=db.get(User,tx.user_id);u.coins+=tx.amount
    db.commit();return {"status":status}
@app.get("/api/v1/admin/settings")
def admin_settings(_:User=Depends(admin_user),db:Session=Depends(get_db)):
    return {s.key:s.value for s in db.scalars(select(Setting)).all()}
@app.put("/api/v1/admin/settings/{key}")
def admin_set_setting(key:str,value:dict,_:User=Depends(admin_user),db:Session=Depends(get_db)):
    s=db.get(Setting,key)
    if not s: s=Setting(key=key,value=value);db.add(s)
    else: s.value=value
    db.commit();return {"saved":True}
