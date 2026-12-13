from random import randint

class Math:
    "Data and function for plus part of app"
    
    def __init__(self):
        """Initialize base info"""
        
        
    def mult_number(self, level=None):
        "Multiply numbers"
        self.first_number = randint(10 ** level, 10 ** (level + 1))
        self.second_number = randint(10 ** level, 10 ** (level + 1))
        self.result = self.first_number * self.second_number
         
    
    def plus_number(self, level=None):
        "Plus numbers"
        self.first_number = randint(10 ** level, 10 ** (level + 1))
        self.second_number = randint(10 ** level, 10 ** (level + 1))
        self.result = self.first_number + self.second_number
        
    
    def minus_number(self, level=None):
        "Minus numbers"
        self.first_number = randint(10 ** level, 10 ** (level + 1))
        self.second_number = randint(10 ** level, self.first_number)
        self.result = self.first_number - self.second_number
        
    
    def divide_numbers(self, level=None):
        "Minus numbers"
        self.first_number = randint(10 ** level, 10 ** (level + 1))
        while True:
            self.second_number = randint(1, 1000)
            self.result = self.first_number / self.second_number
            print(self.result)
            if self.result == int(self.result):
                break
        
    
      
