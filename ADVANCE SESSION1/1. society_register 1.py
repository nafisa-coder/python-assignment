
def add_payment():
    flat = input("Enter flat number: ")
    owner = input("Enter owner name: ")
    month = input("Enter month: ")
    amount = input("Enter maintenance amount: ")

    file = open("payments.txt", "a")
    file.write(flat + "|" + owner + "|" + month + "|" + amount + "\n")
    file.close()

    print("Payment added successfully!")


def view_all():
    file = open("payments.txt", "r")
    data = file.read()
    file.close()

    print("\n{:<12} {:<20} {:<12} {:<12}".format(
        "Flat", "Owner", "Month", "Amount (₹)"
    ))

    total = 0

    lines = data.split("\n")

    for line in lines:
        if line != "":
            fields = line.split("|")

            flat = fields[0]
            owner = fields[1]
            month = fields[2]
            amount = int(fields[3])

            print("{:<12} {:<20} {:<12} {:<12}".format(
                flat, owner, month, amount
            ))

            total = total + amount

    print("\nTotal collected: ₹", total)


def write_summary():
    file = open("payments.txt", "r")
    data = file.read()
    file.close()

    monthly_total = {}

    lines = data.split("\n")

    for line in lines:
        if line != "":
            fields = line.split("|")

            month = fields[2]
            amount = int(fields[3])

            if month in monthly_total:
                monthly_total[month] += amount
            else:
                monthly_total[month] = amount

    file = open("summary.txt", "w")

    for month in monthly_total:
        file.write(month + ": ₹" + str(monthly_total[month]) + "\n")

    file.close()

    print("Summary written successfully!")


# Main menu

while True:
    print("\n===== SOCIETY REGISTER =====")
    print("1. Add payment")
    print("2. View all")
    print("3. Write summary")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_payment()

    elif choice == 2:
        view_all()

    elif choice == 3:
        write_summary()

    elif choice == 4:
        print("Exiting Society Register...")
        break

    else:
        print("Invalid choice!")