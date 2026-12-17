distance = float(input("Enter distance in km: "))
travel_class = input("Enter class (SL, 3A, 2A): ")
age = int(input("Enter age: "))

if distance <= 0:
  print("Invalid distance")

elif distance > 3000:
  print("Distance cannot exceed 3000 km")

elif age < 1 or age > 120:
  print("Invalid age")

elif travel_class == "SL":
  base_fare = distance * 0.80
  concession = 0

  if age >= 60:
      concession = base_fare * 40 / 100
  elif age < 12:
      concession = base_fare * 50 / 100

  final_fare = base_fare - concession
  print("Base Fare: ₹" + str(base_fare))
  print("Concession: ₹" + str(concession))
  print("Final Fare: ₹" + str(final_fare))

elif travel_class == "3A":
  base_fare = distance * 2.10
  concession = 0
  final_fare = base_fare
  print("Base Fare: ₹" + str(base_fare))
  print("Concession: ₹" + str(concession))
  print("Final Fare: ₹" + str(final_fare))

elif travel_class == "2A":
  base_fare = distance * 3.00
  concession = 0
  final_fare = base_fare
  print("Base Fare: ₹" + str(base_fare))
  print("Concession: ₹" + str(concession))
  print("Final Fare: ₹" + str(final_fare))

else:
  print("Invalid travel class")