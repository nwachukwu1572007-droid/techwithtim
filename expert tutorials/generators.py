import sys
def generator(n):
    for i in range(n):
        yield i ** 2
g = generator(10000000000000)

for i in g:
    print(i)

# class Generator:
#     def __init__(self, n):
#         self.n = n
#         self.last = 0

#     def __next__(self):
#             return self.next()
    
#     def next(self):
#         if self.last == self.n:
#                 raise StopIteration()
#         rv = self.last ** 2
#         self.last += 1
#         return rv

# g = Generator(10000000000000)

# while True:
#     try:
#         print(next(g))
#     except StopIteration:
#         break