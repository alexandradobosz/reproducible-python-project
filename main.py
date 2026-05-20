import pandas as pd
import seaborn as sns

# Load dataset
tips = sns.load_dataset("tips")

# Preview
print("Dataset preview:")
print(tips.head())

# Summary statistics
print("\nSummary statistics:")
print(tips.describe())

# Simple aggregation
print("\nAverage tip by day:")
print(tips.groupby("day")["tip"].mean())