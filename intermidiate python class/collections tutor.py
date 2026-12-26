# collections are data structures that are used to store multiple items in a single variable.
import collections
from collections import Counter

# c = Counter('hello world')
# c = Counter(['a', 'a', 'b', 'c', 'c'])
# c = Counter({'a': 1, 'b': 2})
# c = Counter({'cats': 4, 'dogs': 7})

# print(c.most_common(2)) # returns the 2 most common elements in the counter object

c = Counter(a= 4, b=2, c=0, d=-2)
d = Counter(['a', 'b', 'b', 'c'])

print(c + d) # adds the counts of the elements in the two counter objects
print(c - d) # subtracts the counts of the elements in the two counter objects
print(c & d) # returns the minimum of the counts of the elements in the two counter objects
print(c | d) # returns the maximum of the counts of the elements in the two counter