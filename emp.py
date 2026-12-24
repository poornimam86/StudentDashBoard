import pandas as pd
# Create employee dataset
data = {
    "EmpID": [101, 102, 103, 104, 105],
    "EmpName": ["Ravi", "Priya", "Kiran", "Sita", "Arun"],
    "Salary": [25000, 35000, 40000, 30000, 45000]
}
# Convert into DataFrame
df = pd.DataFrame(data)
# Display dataset
print(df)
# Save dataset into CSV file
df.to_csv("emp1.csv", index=False)
print("Dataset created successfully!")
#Add new Recode with missing values
# Read existing employee dataset
df = pd.read_csv("emp1.csv")
# Add a new employee record with missing salary
new_record = {
    "EmpID": 106,
    "EmpName": "Anu",
    "Salary": None  #None represent a missing value in Python
}
# Add new record to DataFrame
df.loc[len(df)] = new_record
# Save updated dataset
df.to_csv("emp1.csv", index=False)
# Display updated dataset
print(df)
print("New employee record added successfully!")
#Now indentify the missing salary using
print(df.isnull().sum())

#Fill the missing values using fillna()
# Read existing employee dataset
df = pd.read_csv("employees.csv")
# Fill missing salary with 30000
df["Salary"] = df["Salary"].fillna(30000)
# Save updated dataset
df.to_csv("employees.csv", index=False)
# Display updated dataset
print("\nAfter filling missing values:")
print(df)
print("\nMissing values filled successfully!")

