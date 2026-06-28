from pydantic import BaseModel
from datetime import datetime

class TransactionCreate(BaseModel):
    account_id: str
    amount: float
    location: str
    timestamp: datetime

class TransactionResponse(BaseModel):
    id: int
    account_id: str
    amount: float
    location: str
    timestamp: datetime
    is_fraud: int

    class Config:
        orm_mode = True