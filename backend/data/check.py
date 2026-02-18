# import pandas as pd

# df = pd.read_csv("human_vital_signs_dataset_2024.csv")

# # print(df.head())
# # print(df.columns)
# # print(df.info())
# df.groupby("Risk Category")["Derived_BMI"].mean()
# df.groupby("Risk Category")["Heart Rate"].mean()


# import pandas as pd

# df = pd.read_csv("human_vital_signs_dataset_2024.csv")

# print("=== DATASET VALIDATION ===")
# print(f"\nTotal rows: {len(df)}")
# print(f"\nColumns: {list(df.columns)}")
# print(f"\n--- Gender Values ---")
# print(df["Gender"].value_counts())
# print(f"\n--- Risk Category Values ---")
# print(df["Risk Category"].value_counts())

import pandas as pd

df = pd.read_csv("human_vital_signs_dataset_2024.csv")

print("\n=== Mean Derived_BMI by Risk Category ===")
print(df.groupby("Risk Category")["Derived_BMI"].mean())

print("\n=== Mean Heart Rate by Risk Category ===")
print(df.groupby("Risk Category")["Heart Rate"].mean())
print("\n=== Correlation with Risk Category ===")
df["Risk Binary"] = df["Risk Category"].map({"Low Risk": 0, "High Risk": 1})
print(df.corr(numeric_only=True)["Risk Binary"].sort_values(ascending=False))

