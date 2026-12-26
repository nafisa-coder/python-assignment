
from format_checker import is_valid_pin, find_mobile

folder = "ADV SESSION9/coctact cleaner/"

with open(folder + "contacts.txt", "r") as file:
    contacts = file.readlines()

with open(folder + "valid_contacts.txt", "w") as valid_file, \
     open(folder + "rejected_contacts.txt", "w") as rejected_file:

    for line in contacts:
        data = line.strip().split(",")

        name = data[0].strip()
        mobile = data[1].strip()
        pin = data[2].strip()

        reasons = []

        if find_mobile(mobile) != mobile:
            reasons.append("Invalid mobile number")

        if not is_valid_pin(pin):
            reasons.append("Invalid PIN code")

        if reasons:
            rejected_file.write(
                f"{name},{mobile},{pin} - {', '.join(reasons)}\n"
            )
        else:
            valid_file.write(f"{name},{mobile},{pin}\n")

print("Contact cleaning completed!")
print("Check valid_contacts.txt and rejected_contacts.txt")

