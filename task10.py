try:
    with open("missing.txt","r") as f:
        f.read()
        print("successfully")
except FileNotFoundError:
  print("error")
    