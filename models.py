from datetime import datetime, timezone
from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey, Text, JSON, Numeric, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base
def now(): return datetime.now(timezone.utc)
class User(Base):
    __tablename__="users"
    id: Mapped[int]=mapped_column(primary_key=True)
    username: Mapped[str|None]=mapped_column(String(40), unique=True, index=True)
    email: Mapped[str|None]=mapped_column(String(255), unique=True, index=True)
    phone: Mapped[str|None]=mapped_column(String(30), unique=True)
    password_hash: Mapped[str]=mapped_column(String(255))
    display_name: Mapped[str]=mapped_column(String(80), default="مستخدم NOVIX")
    bio: Mapped[str]=mapped_column(String(300), default="")
    avatar_url: Mapped[str|None]=mapped_column(String(500))
    cover_url: Mapped[str|None]=mapped_column(String(500))
    role: Mapped[str]=mapped_column(String(20), default="user", index=True)
    is_active: Mapped[bool]=mapped_column(Boolean, default=True)
    is_verified: Mapped[bool]=mapped_column(Boolean, default=False)
    coins: Mapped[int]=mapped_column(Integer, default=0)
    xp: Mapped[int]=mapped_column(Integer, default=0)
    vip_tier: Mapped[str]=mapped_column(String(20), default="free")
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=now)
class RefreshToken(Base):
    __tablename__="refresh_tokens"
    id: Mapped[int]=mapped_column(primary_key=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
    token_hash: Mapped[str]=mapped_column(String(64),unique=True)
    expires_at: Mapped[datetime]=mapped_column(DateTime(timezone=True))
    revoked: Mapped[bool]=mapped_column(Boolean,default=False)
class Resource(Base):
    """Flexible records for rooms, games, communities, events, gifts, stories, VIP plans, etc."""
    __tablename__="resources"
    id: Mapped[int]=mapped_column(primary_key=True)
    kind: Mapped[str]=mapped_column(String(40),index=True)
    owner_id: Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"),index=True)
    title: Mapped[str]=mapped_column(String(180))
    description: Mapped[str]=mapped_column(Text,default="")
    payload: Mapped[dict]=mapped_column(JSON,default=dict)
    status: Mapped[str]=mapped_column(String(20),default="active",index=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
class Post(Base):
    __tablename__="posts"
    id: Mapped[int]=mapped_column(primary_key=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
    body: Mapped[str]=mapped_column(Text,default="")
    media: Mapped[list]=mapped_column(JSON,default=list)
    visibility: Mapped[str]=mapped_column(String(20),default="public")
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
class Message(Base):
    __tablename__="messages"
    id: Mapped[int]=mapped_column(primary_key=True)
    sender_id: Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
    conversation_id: Mapped[str]=mapped_column(String(100),index=True)
    body: Mapped[str]=mapped_column(Text,default="")
    media_url: Mapped[str|None]=mapped_column(String(500))
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
class WalletTransaction(Base):
    __tablename__="wallet_transactions"
    id: Mapped[int]=mapped_column(primary_key=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
    kind: Mapped[str]=mapped_column(String(30))
    amount: Mapped[int]=mapped_column(Integer)
    currency: Mapped[str]=mapped_column(String(12),default="COIN")
    status: Mapped[str]=mapped_column(String(20),default="pending")
    reference: Mapped[str|None]=mapped_column(String(100),unique=True)
    metadata_json: Mapped[dict]=mapped_column(JSON,default=dict)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
class Follow(Base):
    __tablename__="follows"
    id: Mapped[int]=mapped_column(primary_key=True)
    follower_id: Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"))
    followed_id: Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"))
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
    __table_args__=(Index("ix_follow_pair","follower_id","followed_id",unique=True),)
class Notification(Base):
    __tablename__="notifications"
    id: Mapped[int]=mapped_column(primary_key=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
    title: Mapped[str]=mapped_column(String(160))
    body: Mapped[str]=mapped_column(Text)
    category: Mapped[str]=mapped_column(String(40),default="system")
    read: Mapped[bool]=mapped_column(Boolean,default=False)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
class Setting(Base):
    __tablename__="settings"
    key: Mapped[str]=mapped_column(String(100),primary_key=True)
    value: Mapped[dict]=mapped_column(JSON,default=dict)
    updated_at: Mapped[datetime]=mapped_column(DateTime(timezone=True),default=now)
