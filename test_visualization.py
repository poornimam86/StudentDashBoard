import pandas as pd
import matplotlib.pyplot as plt

# Read existing JSON file
df = pd.read_json("students.json")

# Select required columns
df = df[["name", "total_hours"]]

# Remove missing values
df = df.dropna(subset=["name", "total_hours"])

# Create line chart
df.plot(x="name",
        y="total_hours",
        kind="line",
        marker="o",
        color="green",
        linewidth=2,
        label="Study Hours")

plt.title("Student Study Hours")
plt.xlabel("Student Names")
plt.ylabel("Total Study Hours")

plt.grid(True)
plt.show()