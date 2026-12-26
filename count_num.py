list1 = [1, 2, 4, 2, 36, 57, 8]

dict_say = {}

for num in list1:
    if num in dict_say:
        dict_say[num] += 1
    else:
        dict_say[num] = 1

for key, value in dict_say.items():
    print(f"{key}-->{value}")
