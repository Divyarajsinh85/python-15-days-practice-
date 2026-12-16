# introduction to pandas 
# it read BHUMI csv file and it give diff diff type results
# like first 5 colun , last 5 column, perticuler table
 
import pandas as pd

df = pd.read_csv("data/BHUMI.csv")

print("--- First 5 Rows ---")
print(df.head())

print("\n--- Columns & Data Types ---")
print(df.dtypes)

print("\n--- Rating Counts ---")
print(df["behaviour_rating"].value_counts())

print("\n--- Drivers Needing Action ---")
flagged = df[df["needs_action"] == True][
    ["driver_id", "name", "behaviour_score", "behaviour_rating", "total_loss_rupees"]
]
print(flagged.sort_values(by="behaviour_score"))

print("\n--- Total Fleet Loss (Rs.) ---")
print(df["total_loss_rupees"].sum())

df.groupby("behaviour_rating")["total_loss_rupees"].agg(["count", "mean", "sum"])