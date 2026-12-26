import collections
from collections import deque

d = deque("hello", maxlen=5)
d.append("1")
print(d)
# d.append("4")
# d.pop()
# d.popleft()

# d.clear()

# d.extend('456 ')
# d.rotate(1)