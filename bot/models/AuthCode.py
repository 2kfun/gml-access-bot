from sqlalchemy import Column, BigInteger, String, Boolean, DateTime, Integer
from .Base import Base
from datetime import datetime, timezone

class AuthCode(Base):
    __tablename__ = "auth_codes"

    id = Column(Integer, primary_key = True, index = True, nullable = False, autoincrement = True)
    telegram_id = Column(BigInteger, index = True, nullable = False)
    code = Column(String(length = 6), nullable = False)
    is_used = Column(Boolean, default = False, nullable = False)
    expires_at = Column(DateTime(timezone = True), nullable = False)
    
    def mark_as_used(self):
        self.is_used = True
        
    def is_active(self):
        return self.expires_at > datetime.now(timezone.utc)