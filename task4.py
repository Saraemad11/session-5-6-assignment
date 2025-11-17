# create a dictionary for a student
student = {
    "name": "Sara",     # student name
    "age": 20,          # student age
    "grade": 75,        # student grade
    "city": "Cairo"     # student city
}

# add "passed" key (True if grade >= 50, else False)
student["passed"] = student["grade"] >= 50   # check grade

# update the city
student["city"] = "Alex"    # change city to Alex

# remove the age key
student.pop("age")          # delete age

# print all keys and values
for key, value in student.items():   # loop through dictionary
    print(key, ":", value)           # print key and value