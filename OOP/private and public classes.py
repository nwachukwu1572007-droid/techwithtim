class Dog():

    dogs = []
    xc = 5
    
    def __init__(self, name, ):
        self.name = name
        self.dogs.append(self)
    
    @classmethod
    def num_dogs(cls):
        return len(cls.dogs)
    
    @staticmethod
    def bark(n):
        # barks in times
        for _ in range(n):
            print("bark")




Dog.bark(5)