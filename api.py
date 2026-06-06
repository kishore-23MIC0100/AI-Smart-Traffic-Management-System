from flask import Flask, jsonify
from database import TrafficData, session

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "project": "AI Smart Traffic Management System",
        "status": "Running"
    }

@app.route("/api/traffic")
def get_traffic():

    records = session.query(TrafficData).all()

    data = []

    for row in records:
        data.append({
            "id": row.id,
            "timestamp": row.timestamp,
            "vehicle_count": row.vehicle_count,
            "density": row.density,
            "signal_time": row.signal_time
        })

    return jsonify(data)

@app.route("/api/latest")
def latest():

    record = session.query(TrafficData).order_by(
        TrafficData.id.desc()
    ).first()

    if not record:
        return {"message": "No data found"}

    return {
        "timestamp": record.timestamp,
        "vehicle_count": record.vehicle_count,
        "density": record.density,
        "signal_time": record.signal_time
    }

if __name__ == "__main__":
    app.run(debug=True, port=5001)
