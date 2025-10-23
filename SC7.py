# 22. Create a base class Animal with a method sound() that prints 
# 'Animal makes sound'. Then,
# create a subclass Dog that overrides the method to print 'Dog barks'.


#Ans
class Animal : #Define base class Animal
    def sound(self):
        print("Animal makes sound")

class Dog(Animal): #Define subclass Dog
    def sound(self):
        print("Dog barks")
