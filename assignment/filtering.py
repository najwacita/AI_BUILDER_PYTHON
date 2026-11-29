students = [
    {"name": "Lara",  "age": 23, "track": "AI",   "hours_studied": 40, "scores": [85, 90, 78]},
    {"name": "Omar",  "age": 31, "track": "Data", "hours_studied": 12, "scores": [60, 55, 70]},
    {"name": "Rim",   "age": 27, "track": "AI",   "hours_studied": 55, "scores": [95, 88, 92]},
    {"name": "Karim", "age": 19, "track": "Web",  "hours_studied": 8,  "scores": [50, 65, 40]},
    {"name": "Nour",  "age": 25, "track": "AI",   "hours_studied": 30, "scores": [75, 80, 85]},
    {"name": "Sami",  "age": 35, "track": "Data", "hours_studied": 48, "scores": [88, 91, 79]},
]
print(students)
#  Use a loop to build a new list containing only the students in the  AI track. 
# Print how many there are.
mylist =[]
for x in students:
      if  x["track"] == "AI":
        mylist.append(x)

print(mylist)
print("Number of AI students:", len(mylist))
# same line

newlists = [x for x in students if x["track"] == "AI" ]

print(newlists)
print(len(newlists))
#  Build a list of the **names** of all students who studied more than 30 hours.
names = [ n for n in students if n["hours_studied"] >= 30 ]
print(len(names))
for n in names :
    print(n["name"], n["hours_studied"])

#  Build a list of students who are older than 24 AND in the AI track. (Combining conditions is everyday work.)
liststudents = [ x for x  in students if x["age"] >= 24 and  x["track"] == "AI" ]
print(liststudents)

# 8. Calculate the average age of all students.
average_age = sum(student["age"] for student in students)/len(students)
print(" the average of students is ", average_age)
# 9.Calculate the total hours studied across the whole cohort.
sum_total = sum(student["hours_studied"]  for student in students)
print("the total hours is :", sum_total)
# 10. Find the student who studied the most hours. Print their name and hours. (Hint: loop and track the max as you go.)
max_student =max(students, key = lambda student : student["hours_studied"])
print(max_student["name"], max_student["hours_studied"])
# 11.For each student, their final grade is the average of their `scores`.
#  Print each student's name and their final grade, rounded to 1 decimal.
for student in students:
    final_grade = sum(student["scores"]) / len(student["scores"])
    print(student["name"], round(final_grade,1))
                      
# 12. Write a list comprehension that produces a new list of dictionaries,
#  each with only two keys: `name` and `average_score`. 
# This is exactly how you'd prepare data for a report or a model.
list_dict = [
    {
    "name": student["name"],
    "average_score": student["scores"] 
    }
     for student in students
]
print(list_dict)
# Build a dictionary that
#  maps each track to the number of students in it, like `{"AI": 3, "Data": 2, "Web": 1}`.

#
tracks = list(map(lambda student : student["track"], students))
track_count = {tracks.count(tracks)
for track in set(tracks)
}

print(track_count)

#  Create a set of all the unique tracks in the dataset.
#  Explain in a comment why a set is the right tool here instead of a list.
setunique_tracks ={ student["track"] for student in students }
print(setunique_tracks)
#a set is a collection of uniques values 
# no duplicates allowed 
