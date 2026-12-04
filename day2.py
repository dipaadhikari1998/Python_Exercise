age = 25            # int
price = 9.99        # float
name = "Asha"       # str
is_student = True   # bool
nothing = None      # NoneType (means "no value")

for value in [age, price, name, is_student, nothing]:
    print(value, "->", type(value))

# Dynamic typing: same variable, different type
x = 10
print(x, type(x))
x = "ten"
print(x, type(x))