from pydantic import BaseModel, Field, EmailStr
from typing import Any
class Register(BaseModel):
    username: str=Field(min_length=3,max_length=40)
    email: EmailStr|None=None
    phone: str|None=None
    password: str=Field(min_length=8,max_length=128)
    display_name: str=Field(min_length=2,max_length=80)
class Login(BaseModel):
    identifier: str
    password: str
class UserOut(BaseModel):
    id:int; username:str|None; email:str|None; phone:str|None
    display_name:str; bio:str; avatar_url:str|None; role:str
    coins:int; xp:int; vip_tier:str
    model_config={"from_attributes":True}
class ResourceIn(BaseModel):
    kind:str=Field(min_length=2,max_length=40)
    title:str=Field(min_length=1,max_length=180)
    description:str=""
    payload:dict[str,Any]={}
    status:str="active"
class PostIn(BaseModel):
    body:str=""
    media:list[dict]=[]
    visibility:str="public"
class MessageIn(BaseModel):
    conversation_id:str
    body:str=""
    media_url:str|None=None
class WalletRequest(BaseModel):
    amount:int=Field(gt=0)
    method:str
    destination:str
class AdminNotice(BaseModel):
    title:str
    body:str
    category:str="announcement"
