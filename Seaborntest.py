
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_json("students.json")
sns.set_style("whitegrid")
plt.figure(figsize=(9, 5))
"""sns.barplot(
    data=df,
    x="name",
    y="total_hours",
    hue="name",
    palette="Set2",
    legend=False,
    width=0.6,
    edgecolor="black",
    linewidth=1.2
)"""
"""sns.histplot(
    data=df,
    x="total_hours",
    bins=5, #divides the study hour values into five intervals
    color="skyblue",
    edgecolor="black",
    kde=True #Add Smooth distribution curve
)"""
sns.histplot(
    data=df,
    x="total_hours",
    hue="status", #Separates students by status
    bins=5,
    multiple="stack", #Stacks the groups in each bin
    palette="Set2", #Applies different colours
    edgecolor="black"
)

plt.title("Student Study Hours Distribution",
          fontsize=15, fontweight="bold")
plt.xlabel("Student Name", fontsize=12)
plt.ylabel("Total Study Hours", fontsize=12)
plt.xticks(rotation=15)
plt.show()
