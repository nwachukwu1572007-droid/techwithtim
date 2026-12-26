class dog(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.li =[1,3,4]
        
    def speak(self):
        print("hi i am", self.name, 'and i am', self.age, "years old")
    
    def change_age(self, age):
        self.age = age

    def add_weight(self, weight):
        self.weight = weight

tim = dog('tim', 44)
fred = dog('fred', 33)
tim.change_age(5)
tim.speak()
fred.speak()

