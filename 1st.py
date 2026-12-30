# NOTE: call by value
#
def call_by_value(a, b):
    a, b = b, a
    print("inside the function", a, b)


# NOTE:Call by Reference in Python

# NOTE: In Python, there is no traditional call by reference like in C or C++.
# Python uses a mechanism called Call by Object Reference (also known as Call by Sharing)


def call_by_sharing(list1, num):
    list1.append(num)


a = 10
b = 20
print(a, b)
call_by_value(a, b)
print("After running function", a, b)

list1 = [1, 2]
print(list1)
call_by_sharing(list1, 3)
print(list1)

# NOTE: Python follows Call by Object Reference, not traditional call by reference or call by value.
# Remember:
# - Modifying a mutable object inside a function can affect the original object.
# - Reassigning a parameter does not change the caller's variable.
# - Immutable objects cannot be modified in place.
