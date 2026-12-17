distance = float(input("Enter journey distance in km: "))
travel_class = input("Enter travel class (SL, 3A, 2A): ")
age = int(input("Enter passenger age: "))

if distance <= 0:
  print("Error: Distance must be greater than 0 km.")

elif distance > 3000:
  print("Error: Distance cannot exceed 3000 km.")

elif age < 1 or age > 120:
  print("Error: Age must be between 1 and 120.")

elif travel_class == "SL":
  rate = 0.80
  base_fare = distance * rate
  concession = 0

  if age >= 60:
      concession = base_fare * 40 / 100
  elif age < 12:
      concession = base_fare * 50 / 100

  final_fare = base_fare - concession

  print("\n===== RAILWAY TICKET =====")
  print("Class:\t\t" + travel_class)
  print("Distance:\t" + str(distance) + " km")
  print("Age:\t\t" + str(age))
  print("Base Fare:\t₹" + str(base_fare))
  print("Concession:\t₹" + str(concession))
  print("Final Fare:\t₹" + str(final_fare))

elif travel_class == "3A":
  rate = 2.10
  base_fare = distance * rate
  concession = 0
  final_fare = base_fare

  print("\n===== RAILWAY TICKET =====")
  print("Class:\t\t" + travel_class)
  print("Distance:\t" + str(distance) + " km")
  print("Age:\t\t" + str(age))
  print("Base Fare:\t₹" + str(base_fare))
  print("Concession:\t₹" + str(concession))
  print("Final Fare:\t₹" + str(final_fare))

elif travel_class == "2A":
  rate = 3.00
  base_fare = distance * rate
  concession = 0
  final_fare = base_fare

  print("\n===== RAILWAY TICKET =====")
  print("Class:\t\t" + travel_class)
  print("Distance:\t" + str(distance) + " km")
  print("Age:\t\t" + str(age))
  print("Base Fare:\t₹" + str(base_fare))
  print("Concession:\t₹" + str(concession))
  print("Final Fare:\t₹" + str(final_fare))

else:
  print("Error: Invalid travel class. Choose SL, 3A or 2A.")


# TEST 1: SL, 250 km, age 65
# Base Fare: ₹200.0
# Concession: ₹80.0
# Final Fare: ₹120.0

# TEST 2: SL, 100 km, age 8
# Base Fare: ₹80.0
# Concession: ₹40.0
# Final Fare: ₹40.0

# TEST 3: 3A, 400 km, age 35
# Base Fare: ₹840.0
# Concession: ₹0
# Final Fare: ₹840.0

# TEST 4: 2A, -50 km, age 30
# Error: Distance must be greater than 0 km.

# TEST 5: AC, 200 km, age 40
# Error: Invalid travel class. Choose SL, 3A or 2A.