# 20. Write a Python program that defines a class Student with:
# • Attributes: name, age
# • Method: show_info() that prints the name and age
# Then, create an object of the class and call the method.

#Ans 
class student: #Define class student 
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Create an object of the class
student1 = student("Zunni", 20)
# Call the method
student1.show_info()

# # add 1 student 
# student2=student("Hamza",22)
# student2.show_info()