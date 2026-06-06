from database import TrafficData, session

records = session.query(TrafficData).all()

print("\n===== TRAFFIC DATABASE =====\n")

for row in records:
    print(
        f"ID={row.id} | "
        f"Time={row.timestamp} | "
        f"Vehicles={row.vehicle_count} | "
        f"Density={row.density} | "
        f"Signal={row.signal_time}s"
    )
