

# Create a list of students (each student is a dictionary)
students = [
    {"name": "Sara", "score": 90, "attendance": 80},
    {"name": "Ali", "score": 45, "attendance": 70},
    {"name": "Mona", "score": 60, "attendance": 85},
    {"name": "Omar", "score": 88, "attendance": 90}
]

#  Create an empty list to store passing students
passing_students = []

#  Loop through each student
for student in students:
    name = student["name"]
    score = student["score"]
    attendance = student["attendance"]
    
    # Check conditions
    if score >= 85:
        print(name, "- Excellent!")
        passing_students.append(name)  # add to passing list
    elif score >= 50 and attendance >= 75:
        print(name, "- Pass")
        passing_students.append(name)
    else:
        print(name, "- Fail")

#  Count and print how many students passed
print("\nNumber of students passed:", len(passing_students))

#  Try to save passing students to a file
try:
    with open("passing_students.txt", "w") as f:
        for student_name in passing_students:
            f.write(student_name + "\n")
except Exception as e:
    print("Error saving file:", e)
# Try to read the file and print its content
try:
    with open("passing_students.txt", "r") as f:
        print("\nPassing students from file:")
        print(f.read())
except Exception as e:
    print("Error reading file:", e)