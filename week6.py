import pandas as pd
import numpy as np


df = pd.read_csv("students_small.csv")

subject_cols = ["Math", "English", "Science"]
for col in subject_cols:
    df[col] = df[col].fillna(df[col].mean())

df["Average"] = df[subject_cols].mean(axis=1)

df["Result"] = np.where(df["Average"] >= 70, "Pass", "Fail")


df["Best_Subject"] = df[subject_cols].idxmax(axis=1)


print("Pass/Fail Counts:")
print(df["Result"].value_counts())
print("-" * 30)

print("Processed Data:")
print(df)
print("-" * 30)

df_output = df[["Name", "Average", "Result", "Best_Subject"]]
df_output.to_csv("students_group2.csv", index=False)

print("File saved successfully as students_group2.csv with Name, Average, Result, and Best_Subject columns.")