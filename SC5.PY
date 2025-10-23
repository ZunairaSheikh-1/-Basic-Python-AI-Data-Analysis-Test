# 20. Write a Python program that defines a class Student with:
# • Attributes: name, age
# • Method: show_info() that prints the name and age
# Then, create an object of the class and call the method.

#Ans 
# Define the Student class
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method to show student info
    def show_info(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Create an object of the Student class
student1 = Student("Zunaira", 18)

# Call the method
student1.show_info()
# You can create more student objects if needed
student2 = Student("Ali", 22)
student2.show_info()