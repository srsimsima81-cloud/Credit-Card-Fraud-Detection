import pandas as pd
import numpy as np

np.random.seed(42)

rows = 5000

data = {
    "Amount": np.random.uniform(10, 50000, rows),
    "Time": np.random.randint(0, 86400, rows),
    "Location_Risk": np.random.randint(0, 2, rows),
    "Merchant_Risk": np.random.randint(0, 2, rows),
    "Transaction_Count_24H": np.random.randint(1, 20, rows),
}

df = pd.DataFrame(data)

# Fraud logic
df["Class"] = np.where(
    (df["Amount"] > 20000) &
    (df["Location_Risk"] == 1) &
    (df["Merchant_Risk"] == 1),
    1,
    0
)

# add random fraud
extra = np.random.choice(df.index, size=100, replace=False)
df.loc[extra, "Class"] = 1

df.to_csv("data/creditcard_sample.csv", index=False)

print("Dataset created successfully.")
