class Student:
  def __init__(self,name,age,course):
    self.name = name
    self.age = age
    self.course = course

  def display_details(self):
    print(f"Name: {self.name}")
    print(f"Age: {self.age}")
    print(f"Course: {self.course}")

student1 = Student("Alice", 20, "Computer Science")
student1.display_details()

# class Student: student ennoru class create chayyuka.
# __init__ method: student classinte constructor aanu. name, age, course ennivayude values set cheyyunnu.   
# self.name, self.age, self.course : student objectinte attributes aanu.
# display_details() method: studentinte details print cheyyunnu.
# student1 = Student("Alice", 20, "Computer Science") : student1 ennoru object create cheyyunnu.
# student1.display_details() : student1 objectinte details print cheyyunnu.