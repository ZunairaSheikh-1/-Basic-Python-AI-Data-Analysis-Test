# 23. Write Python code to print the mean and median of the column 'Marks' 
# from a dataset students.csv.


# Ans
import pandas as pd #import pandas libarary 
data =pd.read_csv("students.csv") #Load Csv file 
#Calculate mean and median of marks column 
mean_marks = data['Marks'].mean() #Calculate mean
#Calculate median
median_marks = data['Marks'].median()
print("Mean of Marks:", mean_marks) 
print("Median of Marks:", median_marks)