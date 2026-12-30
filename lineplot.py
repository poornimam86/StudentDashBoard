import matplotlib.pyplot as plt

students = ["Poornima", "Rishi", "Anu", "Ravi"]
hours = [10, 8, 12, 6]

# Create line plot
plt.plot(students, hours,
         color="green",
         linewidth=3,
         linestyle="--",
         marker="o",
         markersize=8,
         label="Study Hours")

plt.title("Student Study Hours")
plt.xlabel("Student Names")
plt.ylabel("Study Hours")

plt.grid(True)
plt.legend()

# Save chart in different formats
plt.savefig("student_chart.png")
plt.savefig("student_chart.jpg")
plt.savefig("student_chart.pdf")
plt.savefig("student_chart.svg")

# Display chart
plt.show()