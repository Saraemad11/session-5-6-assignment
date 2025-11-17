# create two sets
setA= {"Sara", "Omar", "Lina"}      # laptop buyers
setB= {"Lina", "Hassan", "Sam"}     # headphone buyers

# intersection (both)
print(setA & setB)   # customers who bought both

# symmetric difference (only one)
print(setB ^ setB)   # customers who bought only one

# union (all customers)
print(setA | setB)   # all unique customers

# add new customer to set A
setA.add("Ali")       # add Ali

# remove customer from set B
setB.discard("Sam")   # remove Sam safely

# print final sets
print(setA)
print(setB)