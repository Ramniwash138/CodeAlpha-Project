import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    "Student": ["A", "B", "C", "D", "E", "F", "G", "H"],
    "Math": [78, 85, 92, 64, 88, 73, 95, 69],
    "Science": [80, 90, 88, 70, 84, 76, 96, 72],
    "English": [75, 82, 91, 68, 86, 74, 94, 71],
    "Gender": ["M", "F", "F", "M", "F", "M", "F", "M"]
}

df = pd.DataFrame(data)
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

sns.set(style="whitegrid")

plt.figure(figsize=(8, 5))
sns.barplot(x="Student", y="Average", data=df, palette="Blues")
plt.title("Average Marks of Students")
plt.savefig("student_average_bar.png")
plt.show()

plt.figure(figsize=(6, 6))
df["Gender"].value_counts().plot.pie(autopct="%1.1f%%", colors=["skyblue", "lightcoral"])
plt.title("Gender Distribution")
plt.ylabel("")
plt.savefig("gender_pie.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.histplot(df["Math"], bins=5, kde=True, color="green")
plt.title("Math Marks Distribution")
plt.savefig("math_histogram.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(data=df[["Math", "Science", "English"]])
plt.title("Subject-wise Score Distribution")
plt.savefig("scores_boxplot.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(x="Math", y="Science", data=df, hue="Gender", s=100)
plt.title("Math vs Science Marks")
plt.savefig("math_science_scatter.png")
plt.show()