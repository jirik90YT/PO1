import random
from datetime import datetime

def generate_ai_signal():
    dirs = ["BUY", "SELL", "NEKUPUJ"]
    d = random.choice(dirs)
    prob = 70 if d != "NEKUPUJ" else 55

    return {
        "id": datetime.utcnow().isoformat(),
        "pair": "EUR/USD",
        "timeframe": "M1",
        "direction": d,
        "probability": prob,
        "reason": "Mocked AI reason for testing",
        "createdAt": datetime.utcnow().isoformat(),
    }
