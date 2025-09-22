import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

#1: Load Dataset ===
df = pd.read_csv("C:/Users/sarat/OneDrive/Documents/Mall_Customers.csv")
print("✅ Dataset Loaded")
print(df.head())

#2: Check for Nulls 
print("\n🔍 Checking for missing values:")
print(df.isnull().sum())

# Fill missing numerical values (if any)
df['Age'] = df['Age'].fillna(df['Age'].median())

df['Annual Income'] = df['Annual Income'].fillna(df['Annual Income'].median())
df['Spending Score'] = df['Spending Score'].fillna(df['Spending Score'].median())

# Fill missing gender with mode
df['Gender'] = df['Gender'].fillna(df['Gender'].mode()[0])

#3: Remove Duplicates ===
before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"\n🧹 Removed {before - after} duplicate rows")

#4: Clean Gender Format ===
df['Gender'] = df['Gender'].str.strip().str.capitalize()

#5: Encode Gender 
df['Gender'] = df['Gender'].map({'Male': 1, 'Female': 0})

#6: Scale Numeric Columns
scaler = StandardScaler()
df[['Age', 'Annual Income', 'Spending Score']] = scaler.fit_transform(
    df[['Age', 'Annual Income', 'Spending Score']]
)
# STEP 5.5: Remove negative values
df = df[(df['Age'] >= 0) &
        (df['Annual Income'] >= 0) &
        (df['Spending Score'] >= 0)]

import pandas as pd

# Load data
df = pd.read_csv("Mall_Customers.csv")

# Rename columns
df.rename(columns={
    "CustomerID": "Customer_ID",
    "Gender": "Gender",
    "Age": "Age",
    "Annual Income (k$)": "Annual_Income_k",
    "Spending Score (1-100)": "Spending_Score"
}, inplace=True)

print(df.head())
print(df.columns)

import numpy as np

np.random.seed(42)

# Added a new column '5_Day_Week' with random Yes/No
df['5_Day_Week'] = np.random.choice(['Yes', 'No'], size=len(df))

print(df.head())
df.to_excel("Mall_Customers_With_5DayWeek.xlsx", index=False)

df.to_excel("Mall_Customers_Clean_Positive.xlsx", index=False)
print("✅ Cleaned positive data saved to Excel")


print("\n✅ Data cleaning complete!")
print(df.head())

df.to_excel("Mall_Customers_Clean.xlsx", index=False)
print("Cleaned data saved to 'Mall_Customers_Clean.xlsx'")
import os 
os.startfile("Mall_Customers_Clean.xlsx")



