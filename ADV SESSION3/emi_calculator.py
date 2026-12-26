
def calculate_emi(principal, annual_rate, months):
    r = annual_rate / 12 / 100
    n = months

    emi = principal * r * (1 + r) ** n / ((1 + r) ** n - 1)

    return emi


while True:
    try:
        principal = float(input("Enter loan amount: "))
        annual_rate = float(input("Enter annual interest rate: "))
        months = int(input("Enter loan duration in months: "))
        break

    except ValueError:
        print("Invalid input! Please enter valid numbers and try again.")


emi = calculate_emi(principal, annual_rate, months)

total_payable = emi * months
total_interest = total_payable - principal

print(f"Monthly EMI: ₹{emi:.2f}")
print(f"Total Payable: ₹{total_payable:.2f}")
print(f"Total Interest: ₹{total_interest:.2f}")



print("\n--- Batch Processing ---")

while True:
    filename = input("Enter filename: ")

    try:
        with open(filename, "r") as file:
            lines = file.readlines()
        break

    except FileNotFoundError:
        print("File not found! Please try again.")

with open("ADV SESSION3/emi_report.txt", "w") as report:
    for line in lines:
        try:
            data = line.strip().split(",")

            name = data[0]
            principal = float(data[1])
            annual_rate = float(data[2])
            months = int(data[3])

            emi = calculate_emi(principal, annual_rate, months)

            result = f"{name}: EMI = ₹{emi:.2f}"
            print(result)
            report.write(result + "\n")

        except ValueError:
            result = "Invalid number in loan request."
            print(result)
            report.write(result + "\n")

        except ZeroDivisionError:
            result = "Cannot calculate EMI with zero interest rate."
            print(result)
            report.write(result + "\n")

        except IndexError:
            result = "Missing information in loan request."
            print(result)
            report.write(result + "\n")
