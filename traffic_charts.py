import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("traffic_data.csv")

plt.figure(figsize=(10,5))

plt.plot(df["Vehicle_Count"])

plt.title("Traffic Volume Analysis")
plt.xlabel("Time")
plt.ylabel("Vehicle Count")

plt.grid(True)

plt.savefig("traffic_analysis.png")

plt.show()

