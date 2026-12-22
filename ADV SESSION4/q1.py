
rooms = {
    "R101": 2,
    "R102": 3,
    "R103": 2,
    "R104": 3,
    "R105": 2,
    "R106": 3
}

students = {
    "R101": [],
    "R102": [],
    "R103": [],
    "R104": [],
    "R105": [],
    "R106": []
}


def allot(student_name, room_no):
    students[room_no].append(student_name)

    return student_name + " allotted to " + room_no


print(allot("Aarav", "R101"))
print(allot("Meera", "R101"))
print(allot("Riya", "R102"))
print(allot("Karan", "R102"))

print(students)
