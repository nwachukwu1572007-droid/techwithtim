import contextlib
from contextlib import contextmanager

@contextlib.contextmanager
def file(filename, method):
    print("Opening file")
    f = open(filename, method)
    try:
        yield f
    finally:
        print("Closing file")
        f.close()

# class File:
#     def __init__(self, filename, method):
#         self.file = open(filename, method)

#     def __enter__(self):
#         print("Opening file")
#         return self.file

#     def __exit__(self,type, value, traceback):
#         print("Closing file")
#         self.file.close()
# with File("test.txt", "w") as f:
#     print("Inside with statement")
#     f.write("This is a test")