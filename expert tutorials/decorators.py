import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        rv = func(*args, **kwargs)
        total = time.time() - start
        print("Total time: ", total)
        return rv
    return wrapper

@timer
def test():
    for i in range(1000):
        pass

test()




# def func(f):
#     def wrapper(*args, **kwargs):
#         print("This is a wrapper function")
#         rv = f(*args, **kwargs)
#         print("End of wrapper function")
#         return rv
#     return wrapper

# @func
# def func2(x, y):
#     print(x)
#     return y
# @func
# def func3():
#     print("This is func3")


# x = func2(5, 10) 
# print(x)