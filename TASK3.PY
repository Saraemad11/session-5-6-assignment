# create a tuple of programming languages
langs = ("Python", "Java", "C++", "C", "GO")   # tuple of 5 languages

# try to change one item
try:
    langs[1] = "SWIFT"       # trying to modify (this will cause error)
except TypeError:
    print("cannot be changed")