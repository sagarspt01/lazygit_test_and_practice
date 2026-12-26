def greet():
    print("Hello Boy")


def add(a, b):
    return a + b


print("a:{:10}".format(100))
print("b:{:>10}".format(100))
print("c:{:^10}".format(100))
print("d:{:010}".format(100))

print("{:0<10}:{:10}".format("apple", 100))
print("{:10}:{:*>10}".format("orange", 2000))
print("{:*<10}:{:10}".format("mango", 75))
print("{:*<10}:{:*>10}".format("pineapple", 1))

a = 28.9887
print("value of  a is {:2f}".format(a))

print("a:{:<10}".format(1000))
print("b:{:>10}".format(100))
print("c:{:^10}".format(10))
print("d:{:010}".format(100))


print("a:{:<10}".format(1000))
print("b:{:>10}".format(100))
print("c:{:^10}".format(10))
print("d:{:010}".format(102))

greet()

add(12, 34)
