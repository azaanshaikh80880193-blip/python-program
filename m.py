
marks = {
    "Student1": 85,
    "Student2": 90,
    "Student3": 78,
    "Student4": 95,
    "Student5": 88
}

# Calculate results
average = sum(marks.values()) / len(marks)
highest = max(marks.values())
lowest = min(marks.values())

# Print results
print("Student Marks:", marks)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
