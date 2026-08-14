import json

student_data = {
    "name": "Alice",
    "age": 20,
    "course": "Computer Science"
}

# Write data to a JSON file
with open("student.json", "w") as file:
    json.dump(student_data, file, indent=4)

print("Data written to student.json") 

# Read data from a JSON file
with open("student.json", "r") as file:
    loaded_data = json.load(file)

print("Data read from student.json:")
print(loaded_data)

#json.dump(student_data, file, indent=4) : student_data dictionary json formatil convert cheyyunnu. fileil write cheyyunnu. indent=4 : json fileil indentation set cheyyunnu.
#json.load(file) : json fileil ninn data read cheyyunnu. loaded_data variableil store cheyyunnu.
# indent=4 : json fileil indentation set cheyyunnu.