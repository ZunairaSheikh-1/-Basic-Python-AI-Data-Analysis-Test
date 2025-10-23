# 21. Create a class Car with a constructor that takes brand and year as 
# inputs and prints them.


#Ans
# Define the Car class
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
        print("Brand:", self.brand)
        print("Year:", self.year)


# Create an object of the Car class
car1 = Car("Toyota", 2022)
# You can create more car objects if needed
car2 = Car("Honda", 2020)
car3 = Car("Ford", 2018)