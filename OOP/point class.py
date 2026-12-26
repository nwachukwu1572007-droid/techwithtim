class point():
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
        self.coords = (self.x, self.y)

    def move(self, x, y):
        self.x += x
        self.y += y

    def __add__(self, p):
        return point(self.x + p.x, self.y + p.y)
    
    def __sub__(self, p):
        return point(self.x - p.x, self.y - p.y)
    

    def __mul__(self, p):
        return self.x * p.x, self.y * p.y
    
    def length(self):
        import math
        return math.sqrt(self.x**2 + self.y**2)
    # comparing
    def __gt__(self, p):
        return self.length() > p.length()
    def __ge__(self, p):
        return self.length() >= p.length()
    def __lt__(self, p):
        return self.length() < p.length()
    def __le__(self, p):
        return self.length() <= p.length()
    def __eq__(self, p):
        return self.length() == p.length()


    def __str__(self):
        return "{" + str(self.x) + "," + str(self.y) + "}"
p1 = point(3,4)
p2 = point(3,2)
p3 = point(1,3)
p4 = point(2,1)

print(p1 == p2)
print(p1 > p2)
print(p1 < p2)