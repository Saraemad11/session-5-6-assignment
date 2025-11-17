import csv   # import csv module

# create CSV file and write data
with open("students.csv", "w", newline="") as x:   # open file to write
    write = csv.writer(x)                           # make writer
    write.writerow(["name", "grade", "attendance"]) # write header
    write.writerow(["Ali", 60, 80])                 # write student 1
    write.writerow(["Sara", 45, 90])                # write student 2
    write.writerow(["Omar", 70, 70])                # write student 3
    write.writerow(["Lina", 55, 85])                # write student 4
    write.writerow(["Mona", 40, 60])                # write student 5

# read CSV file and print students who passed
with open("students.csv", "r") as x:                # open file to read
    read = csv.DictReader(x)                        # read rows as dictionary
    for y in read:                                  # loop through each student
        g = int(y["grade"])                         # get grade
        a = int(y["attendance"])                    # get attendance
        if g >= 50 and a >= 75:                     # check passing
            print(y["name"])                        # print name
