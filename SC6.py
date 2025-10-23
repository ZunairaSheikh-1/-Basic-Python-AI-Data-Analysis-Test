# 21. Create a class Car with a constructor that takes brand and year as 
# inputs and prints them.


#Ans
class Car: #Define class car 
    def __init__(self, brand, year): #Constructor with brand and year as inputs
        self.brand = brand
        self.year = year
        print("Brand:", self.brand) #print brand
        print("Year:", self.year)   #print year

# Create an object of the class
car1 = Car("Toyota", 2020)
car1.show_info()
