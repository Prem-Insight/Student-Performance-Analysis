import pandas as pd
df=pd.read_csv("student_performance.csv")

marks = pd.DataFrame(df["marks"])
print(marks)

# Using the pandas task:----

# tell the first 5 heading of the table:
print(df.head())
# It tell the missing values 
print(df.info())
# It tell the summary value of the datasets 
print(df.describe()) 

print("first 10 marks:",pd.DataFrame(marks[0:10]))



print("last 5 marks:",pd.DataFrame(marks[-5:]))


# to find the toatl numbers of rows and columns
print("Total no. of rows and columns :",df.shape)

# to check the missing values
print("Missing values:",df.isnull().sum())

# to check the dupliacte the records 
print(df.duplicated().sum())

# to check the remove dupliacte the records:
print("Remove dupliactes:",df.drop_duplicates())


avg_marks = df['marks'].mean()
print("Filling value:",df['marks'].fillna(avg_marks))

# data analysis:
print(df.groupby('course_name')['marks'].mean())


print(df.groupby('city')['marks'].mean())

# ascending=True
# ascending=False
print(df.sort_values(by='marks', ascending=False).head(5))

print(df[df['marks']>80])

# count the no of student in each city:
print(df['city'].value_counts())


# Find the course with the highest average marks.
print(df['marks'].mean())

df=pd.DataFrame(
    {
        "Marks":[90-100,75-89,60-74,40-59,"below 40"],
        "Category":["Excellent","Good","Average","below average","Poor"]
    }
)
print(df)


