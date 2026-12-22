
# ==================================================
# PYTHON TOLL PLAZA MANAGEMENT SYSTEM
# ==================================================

print("=" * 55)
print("       NATIONAL HIGHWAY TOLL PLAZA SYSTEM")
print("=" * 55)

# --------------------------------------------------
# 1. INTEGER (int)
# Used to store whole numbers
# --------------------------------------------------

vehicle_count = 0
total_collection = 0


# --------------------------------------------------
# 2. FLOAT (float)
# Used to store decimal numbers
# --------------------------------------------------

fastag_discount = 0.10

# --------------------------------------------------
# 3. STRING (str)
# Used to store text
# --------------------------------------------------

toll_plaza_name = "Hyderabad National Highway"

print("Toll Plaza:", toll_plaza_name)


# --------------------------------------------------
# 4. BOOLEAN (bool)
# Used to store True or False
# --------------------------------------------------

toll_open = True


# --------------------------------------------------
# 5. LIST (list)
# Used to store multiple vehicle names
# --------------------------------------------------

vehicle_types = ["Car", "Bike", "Bus", "Truck"]


# --------------------------------------------------
# 6. TUPLE (tuple)
# Used to store fixed toll rates
# --------------------------------------------------

toll_rates = (80.0, 30.0, 150.0, 200.0)


# --------------------------------------------------
# 7. DICTIONARY (dict)
# Stores vehicle names and their toll rates
# --------------------------------------------------

vehicle_toll = {
    "Car": 80.0,
    "Bike": 30.0,
    "Bus": 150.0,
    "Truck": 200.0
}


# --------------------------------------------------
# 8. SET (set)
# Stores unique vehicle types
# --------------------------------------------------

unique_vehicles = set()


# Store vehicle transaction details
transactions = []


# --------------------------------------------------
# CONDITION: CHECK WHETHER TOLL PLAZA IS OPEN
# --------------------------------------------------

if toll_open == True:

    print("\nToll Plaza Status: OPEN")

else:

    print("\nToll Plaza Status: CLOSED")


# --------------------------------------------------
# LOOP: PROCESS MULTIPLE VEHICLES
# --------------------------------------------------

while toll_open == True:

    print("\nAvailable Vehicle Types:")

    # FOR LOOP
    for vehicle in vehicle_types:

        print("-", vehicle)

    # STRING INPUT
    vehicle_name = input("\nEnter Vehicle Type: ").capitalize()


    # --------------------------------------------------
    # CONDITION: CHECK VEHICLE TYPE
    # --------------------------------------------------

    if vehicle_name in vehicle_toll:

        print("Vehicle Accepted!")

        # Get toll amount from dictionary
        toll_amount = vehicle_toll[vehicle_name]

        # Ask for FASTag availability
        fastag = input("Does the vehicle have FASTag? (yes/no): ").lower()


        # --------------------------------------------------
        # CONDITION: FASTAG DISCOUNT
        # --------------------------------------------------

        if fastag == "yes":

            discount = toll_amount * fastag_discount

            final_amount = toll_amount - discount

            print("FASTag Discount:", discount)

        elif fastag == "no":

            discount = 0

            final_amount = toll_amount

            print("No FASTag Discount")

        else:

            print("Invalid FASTag option. No discount applied.")

            discount = 0

            final_amount = toll_amount


        # --------------------------------------------------
        # UPDATE INTEGER VARIABLES
        # --------------------------------------------------

        vehicle_count = vehicle_count + 1

        total_collection = total_collection + final_amount


        # --------------------------------------------------
        # UPDATE SET
        # --------------------------------------------------

        unique_vehicles.add(vehicle_name)


        # --------------------------------------------------
        # DICTIONARY: STORE TRANSACTION
        # --------------------------------------------------

        transaction = {
            "Vehicle": vehicle_name,
            "Toll Amount": toll_amount,
            "Discount": discount,
            "Final Amount": final_amount,
            "FASTag": fastag
        }

        transactions.append(transaction)


        # --------------------------------------------------
        # DISPLAY PAYMENT DETAILS
        # --------------------------------------------------

        print("\n---------- PAYMENT RECEIPT ----------")

        print("Vehicle:", vehicle_name)

        print("Original Toll:", toll_amount)

        print("Discount:", discount)

        print("Final Payment:", final_amount)

        print("--------------------------------------")


    else:

        print("Invalid Vehicle Type! Please enter a valid vehicle.")


    # --------------------------------------------------
    # CONDITION: CONTINUE OR STOP
    # --------------------------------------------------

    choice = input("\nDo you want to process another vehicle? (yes/no): ").lower()

    if choice == "no":

        toll_open = False

    elif choice != "yes":

        print("Invalid choice. Toll system is closing.")

        toll_open = False


# --------------------------------------------------
# FINAL TOLL PLAZA REPORT
# --------------------------------------------------

print("\n")
print("=" * 55)
print("             FINAL TOLL COLLECTION REPORT")
print("=" * 55)

print("Toll Plaza Name:", toll_plaza_name)

print("Total Vehicles:", vehicle_count)

print("Total Collection: Rs.", total_collection)

print("Unique Vehicle Types:", unique_vehicles)


# --------------------------------------------------
# FOR LOOP: DISPLAY ALL TRANSACTIONS
# --------------------------------------------------

print("\nTRANSACTION HISTORY")

for record in transactions:

    print("\nVehicle:", record["Vehicle"])

    print("Original Toll:", record["Toll Amount"])

    print("Discount:", record["Discount"])

    print("Final Amount:", record["Final Amount"])

    print("FASTag:", record["FASTag"])


print("\nThank You! Toll Plaza System Closed.")

print("=" * 55)
