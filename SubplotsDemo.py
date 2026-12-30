import matplotlib.pyplot as plt

# Prepare student data
names = []
study_hours = []

for student in students:
    if student.total_hours is not None:
        names.append(student.name)
        study_hours.append(student.total_hours)

# Create figure with 1 row and 2 columns
fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# First chart - Bar Chart
ax[0].bar(names, study_hours, color="skyblue")
ax[0].set_title("Student Study Hours")
ax[0].set_xlabel("Student Name")
ax[0].set_ylabel("Total Hours")

# Second chart - Pie Chart
ax[1].pie(
    study_hours,
    labels=names,
    autopct="%1.1f%%"
)
ax[1].set_title("Study Hours Distribution")

plt.tight_layout()
plt.show()