import pandas as pd

# Extract
df = pd.read_csv("data/sales.csv")

# Transform
df["total"] = df["price"] * df["quantity"]

# Load
df.to_csv("output.csv", index=False)

print(df)