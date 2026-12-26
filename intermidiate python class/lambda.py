# # lambda tutorial
# def func(x):
#     return x + 5

# func2 = lambda x: x + 5
# print(func(2))
# print(func2(9))

a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
newlist = list(map(lambda x: x + 5, a))
print(newlist)