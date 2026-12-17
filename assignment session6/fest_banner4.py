
rows = int(input("Enter number of rows (1 to 8): "))

if rows >= 1 and rows <= 8:

    print("Right-angled star triangle:")

    i = 1
    while i <= rows:
        j = 1
        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i + 1

    print("Inverted star triangle:")

    i = rows
    while i >= 1:
        j = 1
        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i - 1

else:
    print("Please enter rows between 1 and 8")


# OUTPUT (Tested with 4 rows):
# Enter number of rows (1 to 8): 4
# Right-angled star triangle:
# *
# **
# ***
# ****
# Inverted star triangle:
# ****
# ***
# **
# *
