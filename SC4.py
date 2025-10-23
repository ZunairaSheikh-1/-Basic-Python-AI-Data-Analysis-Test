# 19. Write code to load a CSV file named 'students.csv' and display the 
# first 3 rows.

#Ans 
import pandas as pd #import pandas libaray 
data =pd.read_csv('students.csv') #Load Csv file 
print(data.head(3)) #display first 3 rows 