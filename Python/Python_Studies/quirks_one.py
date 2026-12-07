# We'll somehow get to Cpython, I think

# Trying to guess what is the result of each:

a = 257
b = 257
print(a is b)

c = int("257")
d = int("257")
print(c is d)
print(type(d))

x = 257
y = int("257")
print(x is y)