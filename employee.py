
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
df.to_csv("employees.csv", index=False)
print("Dataset created successfully!")

#Add new Recode with missing values
# Read existing employee dataset
df = pd.read_csv("employees.csv")
# Add a new employee record with missing salary
new_record = {
    "EmpID": 106,
    "EmpName": "Anu",
    "Salary": None  #None represent a missing value in Python
}
# Add new record to DataFrame
df.loc[len(df)] = new_record
# Save updated dataset
df.to_csv("employees.csv", index=False)
# Display updated dataset
print(df)
print("New employee record added successfully!")

#Now indentify the missing salary using
print(df.isnull().sum())

#Fill the missing values using fillna()
# Read existing employee dataset
df = pd.read_csv("employees.csv")
''''# Display missing values before filling
print("Before filling missing values:")
print(df.isnull().sum())'''
# Fill missing salary with 30000
df["Salary"] = df["Salary"].fillna(30000)
# Save updated dataset
df.to_csv("employees.csv", index=False)
# Display updated dataset
print("\nAfter filling missing values:")
print(df)
print("\nMissing values filled successfully!")

# Now add duplicate record

# Read existing dataset
df = pd.read_csv("employees.csv")
# Add duplicate employee ID
new_record = {
    "EmpID": 103,
    "EmpName": "Kumar",
    "Salary": 50000
}
# Add new record
df.loc[len(df)] = new_record
# Save updated dataset
df.to_csv("employees.csv", index=False)
print(df)

#Detect Duplicate employee IDs
df = pd.read_csv("employees.csv")
# Identify duplicate employee IDs
duplicates = df[df.duplicated(subset="EmpID", keep=False)]
print("Duplicate Employee Records:")
print(duplicates)

#Remove Duplicate records
df = pd.read_csv("employees.csv")
# Remove duplicate employee IDs
df = df.drop_duplicates(subset="EmpID", keep="first")
# Save updated dataset
df.to_csv("employees.csv", index=False)
print("After removing duplicates:")
print(df)

#Converting CSV to JSON file

# Read CSV file
df = pd.read_csv("employees.csv")
# Convert CSV into JSON
df.to_json("employees.json", orient="records", indent=4)
print("CSV file successfully converted into JSON!")

# Read json file
df = pd.read_json("employees.json")
print(df)

#Identify missing values in json
df.loc[len(df)] = [None, "Manoj", None]
print(df)
# Count missing values
print(df.isnull().sum())

#fill missing values in json file
df["EmpID"]= df["EmpID"].fillna(107)
df["Salary"] = df["Salary"].fillna(28000)
print(df)

#Add a duplicate employee ID
df.loc[len(df)] = [103, "Kumar", 50000]
print(df)

#Identify duplicate employee IDs
duplicates = df[df.duplicated(subset="EmpID", keep=False)]

print("Duplicate Employee Records:")
print(duplicates)

#Remove duplicate employee IDs
df = df.drop_duplicates(subset="EmpID", keep="first")
print(df)

#Save the updated JSON dataset
df.to_json("employees.json", orient="records", indent=4)
print("JSON dataset updated successfully!")