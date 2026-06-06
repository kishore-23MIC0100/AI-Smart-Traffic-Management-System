from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Smart Traffic Dashboard</title>
    <style>
        body{
            font-family: Arial;
            background:#f4f4f4;
            padding:20px;
        }

        .card{
            background:white;
            padding:20px;
            margin:10px;
            border-radius:10px;
            box-shadow:0 0 10px rgba(0,0,0,0.1);
        }

        table{
            width:100%;
            border-collapse:collapse;
        }

        th,td{
            border:1px solid #ddd;
            padding:10px;
            text-align:center;
        }

        th{
            background:#007bff;
            color:white;
        }
    </style>
</head>

<body>

<h1>🚦 AI Smart Traffic Dashboard</h1>

<div class="card">
<h2>Total Records: {{ total_records }}</h2>
<h2>Latest Vehicle Count: {{ latest_count }}</h2>
<h2>Traffic Density: {{ density }}</h2>
<h2>Signal Time: {{ signal_time }} sec</h2>
</div>

<div class="card">
<h2>Traffic Data</h2>
{{ table|safe }}
</div>

</body>
</html>
"""

@app.route("/")
def home():

    try:
        df = pd.read_csv("traffic_data.csv")

        latest = df.iloc[-1]

        return render_template_string(
            HTML,
            total_records=len(df),
            latest_count=latest["Vehicle_Count"],
            density=latest["Traffic_Density"],
            signal_time=latest["Signal_Time"],
            table=df.tail(20).to_html(index=False)
        )

    except Exception as e:

        return f"Error: {e}"

if __name__ == "__main__":
    app.run(debug=True)
