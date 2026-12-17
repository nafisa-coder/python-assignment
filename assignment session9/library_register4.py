
shelf = [
    "The Lost World",
    "Wings of Fire",
    "The Secret Garden",
    "Harry Potter",
    "The Blue Umbrella",
    "Alice in Wonderland",
    "The Jungle Book",
    "Treasure Island"
]

choice = ""

while choice != "6":
    print("\nLIBRARY MENU")
    print("1. Show shelf")
    print("2. Issue a book")
    print("3. Add a book")
    print("4. Remove last title")
    print("5. Sort shelf")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Books on shelf:", shelf)

    elif choice == "2":
        title = input("Enter book title to issue: ")

        if title in shelf:
            shelf.remove(title)
            print(title + " has been issued.")
        else:
            print("Book not found on shelf.")

    elif choice == "3":
        title = input("Enter new book title: ")
        position = int(input("Enter position (0 for top): "))

        if position == 0:
            shelf.insert(0, title)
        else:
            shelf.append(title)

        print("Updated shelf:", shelf)

    elif choice == "4":
        if len(shelf) > 0:
            removed_title = shelf.pop()
            print("Removed title:", removed_title)
        else:
            print("Shelf is empty")

    elif choice == "5":
        print("Shelf Z to A:", sorted(shelf, reverse=True))

        shelf.sort()

        print("Shelf A to Z:", shelf)

    elif choice == "6":
        print("Exiting library.")

    else:
        print("Invalid choice.")


# OUTPUT (Example session):
#
# LIBRARY MENU
# 1. Show shelf
# 2. Issue a book
# 3. Add a book
# 4. Remove last title
# 5. Sort shelf
# 6. Exit
# Enter your choice: 1
# Books on shelf: ['The Lost World', 'Wings of Fire', 'The Secret Garden', 'Harry Potter', 'The Blue Umbrella', 'Alice in Wonderland', 'The Jungle Book', 'Treasure Island']
#
# Enter your choice: 2
# Enter book title to issue: Harry Potter
# Harry Potter has been issued.
#
# Enter your choice: 3
# Enter new book title: Python Basics
# Enter position (0 for top): 0
# Updated shelf: ['Python Basics', 'The Lost World', 'Wings of Fire', 'The Secret Garden', 'The Blue Umbrella', 'Alice in Wonderland', 'The Jungle Book', 'Treasure Island']
#
# Enter your choice: 4
# Removed title: Treasure Island
#
# Enter your choice: 5
# Shelf Z to A: ['Wings of Fire', 'The Secret Garden', 'The Lost World', 'The Jungle Book', 'The Blue Umbrella', 'Python Basics', 'Alice in Wonderland']
# Shelf A to Z: ['Alice in Wonderland', 'Python Basics', 'The Blue Umbrella', 'The Jungle Book', 'The Lost World', 'The Secret Garden', 'Wings of Fire']
#
# Enter your choice: 6
# Exiting library.
