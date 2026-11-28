"""Step 4.2: Data Cleaning, Preprocessing, and Exploratory Data Analysis (EDA).

Workflow covered:
1. Build and inspect a raw student dataset (shape, head/tail, info, summary stats)
2. Detect and remove duplicate rows
3. Impute missing numerical values with column medians
4. One-hot encode categorical features (`department`, `gender`)
5. Standardize numerical features (`StandardScaler`: zero mean, unit variance)
6. Combine processed numerical and categorical features into a clean ML-ready matrix
7. Visualize feature distributions using histograms and boxplots
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

# ------------------------------------------
# 1. Create Raw Dataset (with duplicates & NaNs)
# ------------------------------------------
data = {
    "student_id": [
        101, 102, 103, 104, 105,
        106, 107, 108, 109, 110,
        111, 112, 113, 114, 115,
        101, 117, 118, 119, 120,
    ],
    "age": [
        20, 21, 19, 22, np.nan,
        20, 23, 21, 19, 22,
        20, np.nan, 24, 21, 20,
        20, 22, 23, 19, 21,
    ],
    "study_hours": [
        3, 5, 2, 6, 4,
        np.nan, 7, 3, 2, 5,
        4, 6, 8, 3, 5,
        3, 4, np.nan, 2, 6,
    ],
    "attendance": [
        80, 90, 65, 95, 85,
        75, 98, np.nan, 60, 88,
        82, 92, 99, 70, 87,
        80, 78, 94, 55, 91,
    ],
    "exam_score": [
        65, 85, 55, 92, 75,
        68, 96, 72, np.nan, 83,
        78, 89, 98, 60, 86,
        65, 74, 91, 50, 88,
    ],
    "department": [
        "Software Engineering", "Computer Science", "Information Technology",
        "Software Engineering", "Computer Science", "Information Technology",
        "Software Engineering", "Computer Science", "Information Technology",
        "Software Engineering", "Computer Science", "Information Technology",
        "Software Engineering", "Computer Science", "Information Technology",
        "Software Engineering", "Computer Science", "Information Technology",
        "Software Engineering", "Computer Science",
    ],
    "gender": [
        "Male", "Female", "Male", "Female", "Male",
        "Female", "Male", "Female", "Male", "Female",
        "Male", "Female", "Male", "Female", "Male",
        "Male", "Female", "Male", "Female", "Male",
    ],
}

df = pd.DataFrame(data=data)

# ------------------------------------------
# 2. Initial Data Inspection
# ------------------------------------------
print("--- Head & Tail ---")
print(df.head())
print(df.tail())
print("\nRaw Shape:", df.shape)
print("\nSummary Statistics:\n", df.describe())
print("\nDataFrame Info:")
df.info()
print("\nMissing Values per Column:\n", df.isnull().sum())

# ------------------------------------------
# 3. Remove Duplicate Records
# ------------------------------------------
df = df.drop_duplicates()
print("\nShape after removing duplicates:", df.shape)

# ------------------------------------------
# 4. Impute Missing Numerical Values (Median)
# ------------------------------------------
numeric_cols = ["age", "study_hours", "attendance", "exam_score"]
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
print("\nMissing values after median imputation:\n", df.isnull().sum())

# ------------------------------------------
# 5. One-Hot Encode Categorical Columns
# ------------------------------------------
encoded_df = pd.get_dummies(
    df,
    columns=["department", "gender"],
    dtype=int,
)
print("\nEncoded DataFrame Columns:", list(encoded_df.columns))

# ------------------------------------------
# 6. Standardize Numerical Features (z-score)
# ------------------------------------------
scaler = StandardScaler()
standardized_values = scaler.fit_transform(encoded_df[numeric_cols])

scaled_df = pd.DataFrame(
    standardized_values,
    columns=numeric_cols,
    index=df.index,
)
categorical_df = encoded_df.drop(columns=["student_id"] + numeric_cols)

final_data = pd.concat([scaled_df, categorical_df], axis=1)

print("\n--- Final ML-Ready Dataset ---")
print(final_data.head())
print("\nFinal Shape:", final_data.shape)
print("\nRemaining Nulls:\n", final_data.isnull().sum())
print("\nData Types:\n", final_data.dtypes)

# ------------------------------------------
# 7. Exploratory Visualizations (EDA)
# ------------------------------------------
df[numeric_cols].hist(figsize=(12, 8), bins=10, edgecolor="black")
plt.suptitle("Distribution of Student Numerical Features")
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 8))
for idx, column in enumerate(numeric_cols, start=1):
    plt.subplot(2, 2, idx)
    plt.boxplot(df[column])
    plt.title(f"Boxplot of {column}")
    plt.ylabel(column)

plt.tight_layout()
plt.show()
