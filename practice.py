def fibonacci(num):
    if num <= 1:
        return 1
    return fibonacci(num - 1) + fibonacci(num - 2)


val = 10
for i in range(val):
    print(fibonacci(i), end=" ")
