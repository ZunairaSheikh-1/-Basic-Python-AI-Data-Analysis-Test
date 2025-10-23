# 17. Write a program that takes a number from the user and prints 
# whether it’s even or odd.

# ANS
num = int(input("Enter a number: ")) #Enter user number
if num % 2 == 0: #divide by 2 to check even or odd 
    print("Even") #print even if true 
else:
    print("Odd") #print odd if false 