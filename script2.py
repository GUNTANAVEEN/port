import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Generate sample data
np.random.seed(42)
dates = pd.date_range("2025-01-01", periods=30, freq="D")
sales = pd.DataFrame({
    "date": dates,
    "revenue": np.random.randint(500, 2000, 30)
})

# 1. Stats
print("Revenue stats:")
print(sales["revenue"].describe())

# 2. Visualization: line plot (trend)
plt.figure(figsize=(10, 5))
plt.plot(sales["date"], sales["revenue"], marker="o", linestyle="-", color="blue")
plt.title("Daily Revenue Trend")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()