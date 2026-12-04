import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
df=pd.read_csv("student_performance.csv")
print(df)


# Q1-Create a count plot showing the number of students in each city.

sns.countplot(x="city", data=df)

plt.xlabel("City")
plt.ylabel("Number of Students")
plt.title("Number of Students in Each City")
plt.show()

# Q2-Create a bar plot showing average marks for each course.
average_count = df.groupby("course_name")["marks"].mean()
sns.barplot(data= average_count)
plt.show()

# Q3-Create a box plot to compare marks across courses.

sns.boxplot(x="course_name",y="marks",data=df)
plt.show()


# Q4-Create a violin plot showing the distribution of marks
sns.violinplot(x="course_name",y="marks",data=df)
plt.show()

# Q5-Create a heatmap showing correlations between numerical columns.
sns.heatmap(df.corr(numeric_only=True),annot=True)
plt.show()

# Q-6Create a pair plot to explore relationships between age, marks and other numerical variables.
sns.pairplot(df)
plt.show()

# Q7-Create a scatter plot with a regression line for age vs marks.
sns.scatterplot(x="age",y="marks",data=df)
plt.show()







