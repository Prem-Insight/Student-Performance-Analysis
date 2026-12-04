import pandas as pd
df=pd.read_csv("student_performance.csv")

marks = pd.DataFrame(df["marks"])
print(marks)



#Q1- tell the first 5 heading of the table:
print(df.head())

#Q2- It tell the missing values 
print(df.info())

#Q3- It tell the summary value of the datasets 
print(df.describe()) 

#Q4- Display the first 10 marks of students
print("first 10 marks:",pd.DataFrame(marks[0:10]))

#Q5-Display the  marks of last 5 students
print("last 5 marks:",pd.DataFrame(marks[-5:]))


#Q6- To find the toatl numbers of rows and columns
print("Total no. of rows and columns :",df.shape)

#Q7- To check the missing values
print("Missing values:",df.isnull().sum())

#Q8- To check the dupliacte the records 
print(df.duplicated().sum())

#Q9- To check the remove dupliacte the records:
print("Remove dupliactes:",df.drop_duplicates())

Q10- Handle missing marks using the average marks.
avg_marks = df['marks'].mean()
print("Filling value:",df['marks'].fillna(avg_marks))

# data analysis:
#Q11-Calculate average marks by course
print(df.groupby('course_name')['marks'].mean())

#Q12- Calculate average marks by city.
print(df.groupby('city')['marks'].mean())

#Q13-Find the top 5 students based on marks
print(df.sort_values(by='marks', ascending=False).head(5))

#Q14-Find students who scored above 80
print(df[df['marks']>80])


#Q15- count the no of student in each city:
print(df['city'].value_counts())


#Q16- Find the course with the highest average marks.
print(df['marks'].mean())

#Q17-Group students into performance categories.
df=pd.DataFrame(
    {
        "Marks":[90-100,75-89,60-74,40-59,"below 40"],
        "Category":["Excellent","Good","Average","below average","Poor"]
    }
)
print(df)


