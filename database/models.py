from sqlalchemy import Column, Integer, String, Float, DateTime
from database.connection import Base
from datetime import datetime

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(String, index=True)
    amount = Column(Float)
    location = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
    is_fraud = Column(Integer)  # 0 = legit, 1 = fraud