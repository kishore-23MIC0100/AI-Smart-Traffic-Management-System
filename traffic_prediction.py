import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("traffic_data.csv")

if len(df) < 5:
    print("Need more traffic data. Run traffic_detection.py longer.")
    exit()

df["Index"] = range(len(df))

X = df[["Index"]]
y = df["Vehicle_Count"]

model = LinearRegression()
model.fit(X, y)

future = [[len(df)]]

prediction = round(model.predict(future)[0])

print("\n===== AI TRAFFIC PREDICTION =====")
print("Current Vehicles:", df["Vehicle_Count"].iloc[-1])
print("Predicted Vehicles:", prediction)

if prediction < 10:
    print("Predicted Traffic: LOW")
elif prediction < 20:
    print("Predicted Traffic: MEDIUM")
else:
    print("Predicted Traffic: HIGH")
