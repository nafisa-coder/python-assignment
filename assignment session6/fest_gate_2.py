
attempts = 0
unlocked = False

while attempts < 3 and unlocked == False:
    code = input("Enter volunteer code: ")
    attempts = attempts + 1

    if code == "FEST26":
        unlocked = True
    else:
        print("Wrong code")

if unlocked == True:
    print("Gate unlocked")
else:
    print("Locked after 3 wrong attempts")
