# Using numpy----


from numpy.ma import count
import numpy as np
import pandas as pd
df=pd.read_csv("student_performance.csv")
print(df)

#Q1- Create a numpy array using marks
marks = np.array(df["marks"])
print(marks)

#Q2- calculate the mean, mode and median values
means1 = np.mean(df["marks"])
print("mean:",means1)

means1 = np.median(df["marks"])
print("median:",means1)

means1 = np.std(df["marks"])
print("mod:",means1)

print(np.max(marks))
print(np.min(marks))

print("Maximum marks:",np.sum(marks >80))

print("Manimum  marks:",np.sum(marks <40))


#Q3- loc is use to select the specif ccolumn or rows in the dataaset 
high_marks = df.loc[df['marks'] > 75, 'marks'].to_numpy()
print(high_marks)

Average =np.average(df['marks'])
differnces = df['marks']-Average
print("Difference:",differnces)

#Q4- To find the top 10 marks using numpy
marks = np.array(df["marks"])
top_marks = np.sort(marks)[::-1][:10]
print(top_marks)

