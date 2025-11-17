try:
    number=(input("enter a number"))

    num=int(number)
    print(num)
except ValueError:
    print("invalid number entered")
except KeyboardInterrupt:
    print("input called by user")
