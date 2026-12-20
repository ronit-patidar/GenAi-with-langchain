# A dictionary stores data in key-value pairs.

# In C++, it is similar to unordered_map.

student = {
    "name": "Ronit",
    "age": 21,
    "course": "CSE",
    "CGPA": 7.31
}

print(student)
print(student["name"])
print(student["age"])

student["city"] = "Bhopal"

student["age"] = 22

student.pop("age")