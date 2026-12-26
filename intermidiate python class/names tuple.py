import collections
from collections import namedtuple

point = namedtuple('point', 'x y z')

new_point = point(1, 2, 3)
print(new_point._fields)
