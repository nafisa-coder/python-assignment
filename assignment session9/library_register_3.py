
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

while choice != "5":
    print("\nLIBRARY MENU")
    print("1. Show shelf")
    print("2. Issue a book")
    print("3. Add a book")
    print("4. Remove last title")
    print("5. Exit")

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
        print("Exiting library.")

    else:
        print("Invalid choice.")
