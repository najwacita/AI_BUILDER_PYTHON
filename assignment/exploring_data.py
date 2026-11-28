students = [
    {"name": "Lara",  "age": 23, "track": "AI",   "hours_studied": 40, "scores": [85, 90, 78]},
    {"name": "Omar",  "age": 31, "track": "Data", "hours_studied": 12, "scores": [60, 55, 70]},
    {"name": "Rim",   "age": 27, "track": "AI",   "hours_studied": 55, "scores": [95, 88, 92]},
    {"name": "Karim", "age": 19, "track": "Web",  "hours_studied": 8,  "scores": [50, 65, 40]},
    {"name": "Nour",  "age": 25, "track": "AI",   "hours_studied": 30, "scores": [75, 80, 85]},
    {"name": "Sami",  "age": 35, "track": "Data", "hours_studied": 48, "scores": [88, 91, 79]},
]
print(type(students))
print(students[1])
print(students[-1])
#first_student = students.get("name")
print(students[0]["name"])

print(students[-1]["name"])

for student in students:
    if student["name"] == "Rim":
     print(student["scores"])


# Loop through all students and print one line per student: 
# `Lara is 23 years old and studies AI`.
for s in students:
   print(s["name"],"is", s["age"], "years old and studies ",s["track"])


#Part 2: Filtering (the most common data operation)
for st in students:
   new_list = st["track"]

print(new_list)