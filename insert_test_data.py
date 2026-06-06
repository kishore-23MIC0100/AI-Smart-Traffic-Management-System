from database import TrafficData, session
from datetime import datetime

record = TrafficData(
    timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    vehicle_count=15,
    density="MEDIUM",
    signal_time=30
)

session.add(record)
session.commit()

print("Record inserted successfully!")

