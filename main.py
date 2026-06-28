from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import SessionLocal, engine, Base
from database.models import Transaction
from database.schema import TransactionCreate, TransactionResponse
import joblib
import pandas as pd

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Financial Risk Intelligence Platform")

# Load model
model = joblib.load("models/fraud_model.pkl")
le = joblib.load("models/location_encoder.pkl")

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/transactions/", response_model=TransactionResponse)
def create_transaction(tx: TransactionCreate, db: Session = Depends(get_db)):
    # Encode location
    loc_enc = le.transform([tx.location])[0]
    X = pd.DataFrame([[tx.amount, loc_enc]], columns=["amount","location_enc"])
    
    is_fraud = int(model.predict(X)[0])
    
    db_tx = Transaction(
        account_id=tx.account_id,
        amount=tx.amount,
        location=tx.location,
        timestamp=tx.timestamp,
        is_fraud=is_fraud
    )
    db.add(db_tx)
    db.commit()
    db.refresh(db_tx)
    
    return db_tx