students = []

#create a function to add a student

def add_student(name, age, course):
    student = {
        "name": name,
        "age": age,
        "course": course
    }
    students.append(student)
    print(f"Student {name} added successfully.")

#read student details from user input

def view_students():
    if not students:
        print("No students found.")
        return

    for student in students:
        print(f"Name: {student['name']}, Age: {student['age']}, Course: {student['course']}")


#update student details

def update_student(name, new_age=None, new_course=None):
    for student in students:
        if student['name'] == name:
           student['course'] = new_course
           print(f"Student {name} updated successfully.")
           return

    print(f"Student {name} not found.")

# delete student details

def delete_student(name):
    for student in students:
        if student['name'] == name:
            students.remove(student)
            print(f"Student {name} deleted successfully.")
            return

    print(f"Student {name} not found.")

# test the CRUD operations

add_student("Alice", 20, "Computer Science")
add_student("Bob", 22, "Mathematics")

print('\nStudent List:')
view_students()

print('\nUpdating Student:')
update_student("Alice", new_age=21, new_course="Data Science")

print('\nStudent List:')
view_students()

print('\nDeleting Student:')
delete_student("Bob")

print('\nStudent List:')
view_students()

# add_student(name, age, course): student details add cheyyunnu.
# view_students(): student details print cheyyunnu. 
# update_student(name, new_age, new_course): student details update cheyyunnu. name match cheyyunna student find cheyyunnu.
# delete_student(name): student details delete cheyyunnu. name match cheyyunna student

# find cheyyunnu.
# test the CRUD operations: CRUD operations test cheyyunnu. student details add, view, update, delete cheyyunnu.
