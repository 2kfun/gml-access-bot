from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, BigInteger, UUID
from .Base import Base

class Payment(Base):
    __tablename__ = "Payments"

    label = Column(UUID, primary_key = True)
    telegram_id = Column(BigInteger)
    creation_date = Column(DateTime(timezone = True), default = lambda: datetime.now(timezone.utc))
    extension_time = Column(BigInteger)
    worked_off_date = Column(DateTime(timezone = True), default = None)

    def done(self):
        self.worked_off_date = datetime.now(timezone.utc)