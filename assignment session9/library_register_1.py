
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

while choice != "3":
    print("\nLIBRARY MENU")
    print("1. Show shelf")
    print("2. Issue a book")
    print("3. Exit")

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
        print("Exiting library.")

    else:
        print("Invalid choice.")
