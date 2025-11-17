
# create list of employee dictionaries
employees = [
    {"name": "Ali", "salary": 5000, "department": "IT"},
    {"name": "Sara", "salary": 4500, "department": "HR"},
    {"name": "Omar", "salary": 6000, "department": "IT"}
]

# print all employee names
for emp in employees:                # loop through list
    print(emp["name"])               # print name

# calculate total salary
total = 0                            # start at 0
for emp in employees:
    total += emp["salary"]           # add salary

print("Total salary:", total)        # print total

# print employees in IT department
for emp in employees:
    if emp["department"] == "IT":    # check department
        print(emp["name"])           # print name in IT