
visitor_count = 0

name = input("Enter visitor name (type done to finish): ")

while name != "done":
    visitor_count = visitor_count + 1
    name = input("Enter visitor name (type done to finish): ")

print("Total visitors entered:", visitor_count)
