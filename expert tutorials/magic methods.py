from queue import Queue as q
import inspect

class Queue(q):
    def __repr__(self):
        return f"Queue({self.qsize()})"
    def __add__(self, item):
        self.put(item)  

qu = Queue()
qu + 9
qu + 5
print(qu)  # Output: Queue(0)       


#  class Person:
#     def __init__(self, name):
#         self.name = name
#     def __repr__(self):
#         return f"Person({self.name})"
#     def __mul__(self, x):
#         if type(x) is not int:
#             raise Exception("invalid argument, must be int")
#         self.name = self.name * x    
# p = Person("Alice")
# p*4
# print(p)  # Output: Person(Alice)