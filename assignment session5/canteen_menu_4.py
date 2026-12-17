
board_name = "Green Valley College Canteen"

vowel_count = 0
space_count = 0

for letter in board_name:
    if letter in "aeiouAEIOU":
        vowel_count = vowel_count + 1

    if letter == " ":
        space_count = space_count + 1

print("Canteen Board: " + board_name)
print("Number of vowels: " + str(vowel_count))
print("Number of spaces: " + str(space_count))


# OUTPUT:
# Canteen Board: Green Valley College Canteen
# Number of vowels: 10
# Number of spaces: 3

