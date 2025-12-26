import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("../data/student_data.csv")

# Calculate average marks
df["average"] = df[["maths", "science", "english"]].mean(axis=1)

# Sort top students
top_students = df.sort_values(by="average", ascending=False)
print(top_students)

# Visualization
plt.bar(df["name"], df["average"])
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.title("Student Performance Analysis")
plt.savefig("../output/performance_charts.png")
plt.show()
