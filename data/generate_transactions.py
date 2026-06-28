import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_transactions(n=1000):
    accounts = [f"ACC{1000+i}" for i in range(50)]
    locations = ["Lagos", "Abuja", "Port Harcourt", "Kano"]
    
    data = []
    for _ in range(n):
        account = random.choice(accounts)
        amount = round(np.random.exponential(scale=1000), 2)
        location = random.choice(locations)
        timestamp = datetime.utcnow() - timedelta(days=random.randint(0,30))
        
        # Introduce some fraud patterns
        is_fraud = 0
        if amount > 5000 and location != "Lagos":
            is_fraud = 1
        if random.random() < 0.02:  # random 2% fraud
            is_fraud = 1
        
        data.append([account, amount, location, timestamp, is_fraud])
    
    df = pd.DataFrame(data, columns=["account_id","amount","location","timestamp","is_fraud"])
    df.to_csv("data/transactions.csv", index=False)
    print("Generated transactions.csv with", n, "records")
    return df

if __name__ == "__main__":
    generate_transactions(1000)