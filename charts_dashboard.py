from flask import Flask
from database import TrafficData, session
import plotly.express as px

app = Flask(__name__)

@app.route("/")
def dashboard():

    records = session.query(TrafficData).all()

    if not records:
        return "<h1>No Traffic Data Available</h1>"

    latest = records[-1]

    vehicle_count = latest.vehicle_count
    density = latest.density
    signal_time = latest.signal_time

    emergency_status = "YES" if density == "EMERGENCY" else "NO"

    ids = [r.id for r in records]
    vehicles = [r.vehicle_count for r in records]

    fig = px.line(
        x=ids,
        y=vehicles,
        markers=True,
        title="Traffic Volume Trend"
    )

    fig.update_layout(
        height=450
    )

    chart = fig.to_html(full_html=False)

    html = f"""
    <!DOCTYPE html>
    <html>

    <head>

        <title>AI Smart Traffic Management System</title>

        <meta http-equiv="refresh" content="5">

        <style>

            body {{
                font-family: Arial, sans-serif;
                background-color: #f4f6f9;
                margin: 0;
                padding: 20px;
            }}

            h1 {{
                text-align: center;
                color: #333;
            }}

            .cards {{
                display: flex;
                gap: 20px;
                justify-content: center;
                flex-wrap: wrap;
                margin-bottom: 30px;
            }}

            .card {{
                width: 220px;
                padding: 20px;
                border-radius: 15px;
                color: white;
                text-align: center;
                box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
            }}

            .vehicles {{
                background: #007bff;
            }}

            .density {{
                background: #28a745;
            }}

            .signal {{
                background: #ff9800;
            }}

            .emergency {{
                background: #dc3545;
            }}

            .value {{
                font-size: 40px;
                font-weight: bold;
            }}

            .chart {{
                background: white;
                padding: 20px;
                border-radius: 15px;
                box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
            }}

        </style>

    </head>

    <body>

        <h1>🚦 AI Smart Traffic Management Dashboard</h1>

        <div class="cards">

            <div class="card vehicles">
                <h2>🚗 Vehicles</h2>
                <div class="value">{vehicle_count}</div>
            </div>

            <div class="card density">
                <h2>🚦 Density</h2>
                <div class="value">{density}</div>
            </div>

            <div class="card signal">
                <h2>⏱ Signal</h2>
                <div class="value">{signal_time}s</div>
            </div>

            <div class="card emergency">
                <h2>🚑 Emergency</h2>
                <div class="value">{emergency_status}</div>
            </div>

        </div>

        <div class="chart">
            {chart}
        </div>

    </body>

    </html>
    """

    return html


@app.route("/api/latest")
def latest():

    record = session.query(TrafficData)\
        .order_by(TrafficData.id.desc())\
        .first()

    if not record:
        return {"message": "No data"}

    return {
        "id": record.id,
        "timestamp": record.timestamp,
        "vehicle_count": record.vehicle_count,
        "density": record.density,
        "signal_time": record.signal_time
    }


if __name__ == "__main__":
    app.run(debug=True, port=5002)
