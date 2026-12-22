
class InvalidRoomError(Exception):
    pass


class RoomFullError(Exception):
    pass


class DuplicateStudentError(Exception):
    pass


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

    if room_no not in rooms:
        raise InvalidRoomError("Invalid room!")

    for room in students:
        if student_name in students[room]:
            raise DuplicateStudentError("Student already allotted!")

    if len(students[room_no]) >= rooms[room_no]:
        raise RoomFullError("Room is full!")

    students[room_no].append(student_name)

    return student_name + " allotted to " + room_no


while True:

    print("\n1. Allot student")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        name = input("Enter student name: ")
        room = input("Enter room number: ")

        try:
            print(allot(name, room))

        except InvalidRoomError as e:
            print(e)

        except RoomFullError as e:
            print(e)

        except DuplicateStudentError as e:
            print(e)

    elif choice == "2":
        break

    else:
        print("Invalid choice!")
