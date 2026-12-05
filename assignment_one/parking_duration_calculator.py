# 2. Parking fee calculator
# Calculate a parking charge using these rules:
# - First hour: 50.
# - Each additional started hour: 30.
# - Maximum charge for a stay of up to 24 hours: 300.
# - Accept a duration in minutes between 1 and 1,440.
# Test durations of 1, 60, 61, 120, and 1,440 minutes.

minutes = int(input("Enter parking duration in minutes: "))

if minutes < 1 or minutes > 1440:
    print("Invalid duration. Enter between 1 and 1440 minutes.")

else:
    if minutes <= 60:
        charge = 50

    else:
        additional_hours = (minutes - 60 + 59) // 60

        charge = 50 + (additional_hours * 30)

    charge = min(charge, 300)

    print(f"Parking Duration: {minutes} minutes")
    print(f"Total Parking Fee: Rs. {charge}")
