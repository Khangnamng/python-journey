#students = {
    #"Harry Potter": "Gryffindor",
    #"Hermione Granger": "Gryffindor",
    #"Ron Weasley": "Gryffindor",
    #"Draco Malfoy": "Slytherin",
#}

#for student in students:
  #  print(student, students[student], sep=", ")

students = [
    {"name": "Harry Potter", "house": "Gryffindor"},
    {"name": "Hermione Granger", "house": "Gryffindor"},
    {"name": "Ron Weasley", "house": "Gryffindor"},
    {"name": "Draco Malfoy", "house": "Slytherin"}
]

for student in students:
    print(student["name"], student["house"], sep=", ")