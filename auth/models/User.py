from datetime import datetime, timedelta, timezone
from sqlalchemy import Column, String, DateTime, BigInteger, Boolean
from .Base import Base
from uuid import uuid4

class User(Base):
    __tablename__ = "Users"

    telegram_id = Column(BigInteger, primary_key = True)
    mc_name = Column(String(16), unique = True, nullable = False)
    uuid = Column(String(36), unique=True, default=lambda: str(uuid4()))
    register_date = Column(DateTime(timezone = True), default = lambda: datetime.now(timezone.utc))
    access_expire_date = Column(DateTime(timezone = True), default = lambda: datetime.now(timezone.utc))
    is_banned = Column(Boolean, default = False)

    def has_active_access(self) -> bool:
        return self.access_expire_date > datetime.now(timezone.utc)
    
    def extend_access(self, seconds: int):
        now = datetime.now(timezone.utc)
        if self.access_expire_date > now:
            self.access_expire_date += timedelta(seconds = seconds)
        else:
            self.access_expire_date = now + timedelta(seconds = seconds)
        
    def set_expire_date(self, date):
        self.access_expire_date = date
        
    def ban(self):
        self.is_banned = True
        
    def unban(self):
        self.is_banned = False