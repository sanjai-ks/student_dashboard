import os, random
import matplotlib
matplotlib.use("TkAgg")
import pandas as pd, numpy as np, matplotlib.pyplot as plt, seaborn as sns

# Create sample data if the file is missing
if not os.path.exists("students.csv"):
    rows = []
    for i in range(1, 51):
        hours = random.randint(1, 8)
        rows.append({
            "StudentID": i,
            "Department": random.choice(["IT", "CSE", "ECE", "EEE"]),
            "StudyHours": hours,
            "Attendance": random.randint(60, 100),
            "Marks": 35 + hours * 7 + random.randint(-8, 8)
        })
    rows[4]["Marks"] = None
    rows.append(rows[0])
    pd.DataFrame(rows).to_csv("students.csv", index=False)

df = pd.read_csv("students.csv")

print(df.head())
print(df.shape)
df.info()
print("Duplicates:", df.duplicated().sum())
print(df.isnull().sum())
print(df.describe())

df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(df["Marks"].median())

plt.figure(figsize=(7,5))
plt.hist(df["Marks"], bins=10, color="skyblue", edgecolor="black")
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.show()

plt.figure(figsize=(8,5))
df.groupby("Department")["Marks"].mean().plot(kind="bar", color="orange", edgecolor="black")
plt.title("Average Marks by Department")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.show()

plt.figure(figsize=(7,5))
plt.scatter(df["StudyHours"], df["Marks"], color="green", alpha=0.6)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()

plt.figure(figsize=(6,5))
sns.boxplot(y=df["Marks"], color="lightcoral")
plt.title("Box Plot of Marks")
plt.show()

corr = df.select_dtypes(include=np.number).corr()
print(corr)
plt.figure(figsize=(7,5))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()
