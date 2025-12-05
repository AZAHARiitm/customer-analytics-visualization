import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_style("whitegrid")
sns.set_context("talk")

np.random.seed(42)
segments = ["Budget", "Regular", "Premium", "VIP"]

data = {"Segment": [], "PurchaseAmount": []}
for seg in segments:
    if seg == "Budget":
        purchases = np.random.normal(500, 150, 200)
    elif seg == "Regular":
        purchases = np.random.normal(1200, 300, 200)
    elif seg == "Premium":
        purchases = np.random.normal(3000, 600, 200)
    else:
        purchases = np.random.normal(7000, 1500, 200)

    purchases = np.clip(purchases, 50, None)
    data["Segment"].extend([seg] * len(purchases))
    data["PurchaseAmount"].extend(purchases)

df = pd.DataFrame(data)

plt.figure(figsize=(8, 8))   # 8 inches * 64 dpi = 512 px
sns.boxplot(data=df, x="Segment", y="PurchaseAmount", palette="Set2")
plt.title("Purchase Amount Distribution by Customer Segment", fontsize=18)
plt.xlabel("Customer Segment", fontsize=14)
plt.ylabel("Purchase Amount (₹)", fontsize=14)

plt.savefig("chart.png", dpi=64, bbox_inches="tight")
plt.close()
