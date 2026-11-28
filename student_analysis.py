# =====================================================
# TASK 1: CREATE A STUDENT CLASS
# =====================================================

# Question:
# Create a class named Student.

# Attributes:
# 1. student_id
# 2. name
# 3. age
# 4. gender
# 5. city

# Methods:
# 1. display_student_details()
# 2. update_student_city()
# 3. calculate_age_category()

 class student:

     def __init__(self,student_id,name,age,gender,city):
         self.student_id= student_id
         self.name= name
         self.age= age
         self.gender=gender
         self.city=city


     def display_student_details(self):
         print("student_id" ,self.student_id)
         print("name" ,self.name)
         print("age" ,self.age)
         print("gender" ,self.gender)
         print("city" ,self.city)    
    
     def update_student_city(self,city):
         self.city= city
         print("city",self.city)

     def calculate_age_category(self,age):
         if age < 18:
             print("Minor")
         elif age <= 25:
             print("young")
         else:
             print("Adult")    
                
 student1= student(101,"Prem",25,"Male","Jaipur")                
 student1.display_student_details()

 student1.update_student_city("Delhi")
 student1.calculate_age_category(45)


# =====================================================
# TASK 2: CREATE A COURSE CLASS
# =====================================================

# Question:
# Create a class named Course.

# Attributes:
# 1. course_id
# 2. course_name
# 3. duration
# 4. fees

# Methods:
# 1. display_course_details()
# 2. calculate_discount()

 class course:
     def __init__(self,course_id,course_name,duration,fees):
         self.course_id = course_id
         self.course_name = course_name
         self.duration= duration
         self.fees= fees
    
     def display_course_details(self):
         print("course_id", self.course_id)
         print("course_name", self.course_name)
         print("duration", self.duration)
         print("fees", self.fees)
    
     def calculate_discount(self,discount_percent):
         discount= (self.fees * discount_percent) / 100
         final_fee = self.fees - discount
        
         print("Discount" ,discount)
         print("final fee",final_fee)

 course1= course(101,"BCA",3,450000)
 course1.display_course_details()        
 course1.calculate_discount(20)

# =====================================================
# TASK 3: CREATE A RESULT CLASS
# =====================================================

# Question:
# Create a class named Result.

# Attributes:
# 1. student_id
# 2. course_id
# 3. marks
# 4. attendance

# Methods:
# 1. calculate_grade()
# 2. calculate_percentage()
# 3. check_pass_fail()

class Result_class:

    def __init__(self,student_id,course_id,marks,attendance):
        self.student_id = student_id
        self.course_id = course_id 
        self.marks= marks
        self.attendance = attendance 
    

    def calculate_grade(self,marks):
        if self.marks > 50:
            print("Grade - C")
        elif self.marks > 60:
            print("Grade-B")
        else:
            print("Grade-A")

    def calculate_percentage(self):
        percentage = (self.marks / 100) / 100
        return percentage           
    
    def check_pass_fail(self):
        if self.marks > 50:
            print("Pass")
        else:
            print("fail")

Result_class2 = Result_class(1,101,75,55)
Result_class2.calculate_grade(75)
Result_class2.check_pass_fail()
Result_class2.calculate_percentage()




