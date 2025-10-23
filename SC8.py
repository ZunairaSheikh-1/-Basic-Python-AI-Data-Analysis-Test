# 23. Write Python code to print the mean and median of the column 'Marks' 
# from a dataset students.csv.


# Ans
import pandas as pd

# Read the dataset
df = pd.read_csv("students.csv")

# Calculate mean and median of the 'Marks' column
mean_marks = df['Marks'].mean()
median_marks = df['Marks'].median()

# Print results
print("Mean of Marks:", mean_marks)
print("Median of Marks:", median_marks)
