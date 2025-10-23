# 18. Write a Python code to input a string and count how many 
# vowels (a, e, i, o, u) it contains.

# Ans
String=input("Enter a string") #Input string form user
vowels = "aeiou" #Define vowels
count = 0  #intialize count to zero
for char in String: #iterate through each character in string
    if char in vowels: #check if character is a vowel
        count += 1  #increment count if true 
print("Number of vowels:", count)
