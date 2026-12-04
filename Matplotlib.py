from pandas.core.indexes import category
from D2 import marks
from D1 import course
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
df=pd.read_csv("student_performance.csv")
print(df)


#Q1-Create a bar plot showing the average marks obtained by students in each course.

avg_marks = df.groupby("course_name")["marks"].mean()
plt.bar(avg_marks.index,avg_marks.values)
plt.xlabel("students")
plt.ylabel("Average marks")
plt.title("Average marks of students")
plt.show()

# Q2-Line chart- Create a line chart that show relation ship b/w marks and exam_dates.
# while calculating many student marks take it average it become easier to plot on the graphs 

df["exam_date"]=pd.to_datetime(df["exam_date"])
# It read the plain text into real-dates columns 
average_date = df.groupby("exam_date")["marks"].mean()
plt.plot(average_date.index,average_date.values,marker=0)
plt.xlabel("Exam_date")
plt.ylabel("marks")
plt.title("Marks vs Exam_dates")
plt.xticks(rotation=45)
plt.show()


# Q-3 Pie Chart: Percentage of students in each performance category.
import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("student_performance.csv")

# Create performance categories

def performance_category(marks):
      if marks >=90:
         return "excellent"
     elif marks >= 70:
         return "Good"
     elif marks >= 50:
         return "Average"
 df["category"] = df["marks"].apply(performance_category) 
  # This is a category

 category_count = df["category"].value_counts() this  count the each how many appers 
 # we count the category columns 

plt.pie(category_count, labels=category_count.index,autopct="%1.1f%%")
plt.title("Percentage of student in each category ")
plt.show()

# Q4-Histogram: Distribution of examination marks.


plt.hist(marks,edgecolor="black")
plt.xlabel("Examination Marks")
plt.ylabel("Number of Students")
plt.title("Distribution of Examination Marks")
plt.show()


# Q5-Scatter Plot: Relationship between student age and marks.

plt.scatter(df["age"],df["marks"])
plt.xlabel("Age")
plt.ylabel("marks")
plt.title("Age vs Marks")
plt.show()


# Q6-Box Plot: Distribution of marks in different courses.
df.boxplot(column="marks", by="course_name")
plt.boxplot(df["marks"])
plt.xlabel("course_name")
plt.ylabel("marks")
plt.title("marks vs course_name ")
plt.show()
