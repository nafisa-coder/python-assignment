
file = open("issue_log.txt", "r")

line_index = []
line_number = 1

while True:
    position = file.tell()
    line = file.readline()

    if line == "":
        break

    line_index.append((line_number, position))
    line_number += 1

file.close()


def show_all():
    file = open("issue_log.txt", "r")

    print("\nAll Entries:")

    for number, position in line_index:
        file.seek(position)
        print(number, file.readline().strip())

    file.close()


def jump_line():
    choice = int(input("Enter line number: "))

    for number, position in line_index:
        if number == choice:
            file = open("issue_log.txt", "r")
            file.seek(position)
            print(file.readline().strip())
            file.close()
            return

    print("No such line")


def last_three():
    file = open("issue_log.txt", "r")

    print("\nLast 3 Entries:")

    for number, position in line_index[-3:]:
        file.seek(position)
        print(number, file.readline().strip())

    file.close()


while True:
    print("\n===== LIBRARY LOG VIEWER =====")
    print("A. Show all")
    print("J. Jump to a line")
    print("R. Show last 3 entries")
    print("Q. Quit")

    choice = input("Enter your choice: ").upper()

    if choice == "A":
        show_all()

    elif choice == "J":
        jump_line()

    elif choice == "R":
        last_three()

    elif choice == "Q":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")
