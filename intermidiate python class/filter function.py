# filter function is used to filter out items from a list based on a condition. It takes a function and an iterable as arguments and returns an iterator that produces the items from the iterable for which the function returns True.

def add7(x):
    return x + 7

def isodd(x):
    return x % 2 != 0

a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

b = list(filter(isodd, a)) 
print(b)