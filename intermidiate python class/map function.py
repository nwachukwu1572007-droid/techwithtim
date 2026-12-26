# maap function is used to apply a function to all the items in an iterable (like a list) and return a map object (which is an iterator).
li = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def func(x):
    return x ** x

print(list(map(func, li)))
# newlist = []
# for x in li:
#     newlist.append(func(x))

# print(newlist)