import inspect

def func(x):
    if x == 1:
        def rv():
            print("x is equal to 1")
    else:
        def rv():
            print("x is not equal to 1")
    return rv

new_func = func(2)
print(inspect.getmembers(new_func))