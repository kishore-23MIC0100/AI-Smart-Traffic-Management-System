from database import TrafficData, session
from datetime import datetime
import random

for i in range(50):

    vehicles = random.randint(5, 40)

    if vehicles < 10:
        density = "LOW"
        signal = 20
    elif vehicles < 20:
        density = "MEDIUM"
        signal = 30
    else:
        density = "HIGH"
        signal = 45

    record = TrafficData(
        timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        vehicle_count=vehicles,
        density=density,
        signal_time=signal
    )

    session.add(record)

session.commit()

print("50 records inserted successfully!")
