from datetime import datetime
import csv
import json


# GREENCITY WASTE MANAGEMENT SYSTEM

WASTE_TYPES = ["Plastic", "Organic", "Paper", "Metal", "Glass"]

RECYCLABLE = ["Paper", "Organic", "Glass"]

LOW_RATE = 40


# INITIAL COLLECTION DATA


DEFAULT_COLLECTIONS = [
    {
        "id": "R1", "area": "Jayanagar",
        "type": "Plastic", "quantity": 40,
        "date": "20-12-2026", "status": "Pending"
    },
    {
        "id": "R2", "area": "Jayanagar",
        "type": "Organic", "quantity": 60,
        "date": "20-12-2026", "status": "Completed"
    },
    {
        "id": "R3", "area": "Hebbal",
        "type": "Organic", "quantity": 90,
        "date": "21-12-2026", "status": "Pending"
    },
    {
        "id": "R4", "area": "Hebbal",
        "type": "Paper", "quantity": 20,
        "date": "21-12-2026", "status": "Completed"
    },
    {
        "id": "R5", "area": "Whitefield",
        "type": "Metal", "quantity": 50,
        "date": "22-12-2026", "status": "Pending"
    },
    {
        "id": "R6", "area": "Banashankari",
        "type": "Glass", "quantity": 30,
        "date": "22-12-2026", "status": "Pending"
    }
]


# =====================================================
# COMMON VALIDATION FUNCTIONS
# =====================================================

def get_quantity():

    while True:

        try:
            quantity = float(input("Enter quantity in kg: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")

            else:
                return quantity

        except ValueError:
            print("Please enter a valid number.")


def get_date():

    while True:

        date = input("Enter date (DD-MM-YYYY): ")

        try:
            datetime.strptime(date, "%d-%m-%Y")
            return date

        except ValueError:
            print("Invalid date. Please use DD-MM-YYYY.")


def get_waste_type():

    while True:

        print("Available types:", ", ".join(WASTE_TYPES))

        waste_type = input("Enter waste type: ").strip().title()

        if waste_type in WASTE_TYPES:
            return waste_type

        print("Invalid waste type. Try again.")


def find_record(record_id):

    for record in collections:

        if record["id"].lower() == record_id.lower():
            return record

    return None


# =====================================================
# PART A - WASTE COLLECTION MANAGEMENT
# =====================================================

# 1. Add collection record

def add_record():

    print("\n--- Add Collection Record ---")

    record_id = input("Enter record ID: ").strip()

    if not record_id:
        print("Record ID cannot be empty.")
        return

    if find_record(record_id):
        print("Record ID already exists.")
        return

    area = input("Enter area name: ").strip()

    if not area:
        print("Area name cannot be empty.")
        return

    waste_type = get_waste_type()
    quantity = get_quantity()
    date = get_date()

    record = {
        "id": record_id,
        "area": area,
        "type": waste_type,
        "quantity": quantity,
        "date": date,
        "status": "Pending"
    }

    collections.append(record)

    save_collections()

    print("Collection record added successfully!")


# Display one record

def print_record(record):

    print("-" * 45)

    print("Record ID :", record["id"])
    print("Area      :", record["area"])
    print("Waste Type:", record["type"])
    print("Quantity  :", record["quantity"], "kg")
    print("Date      :", record["date"])
    print("Status    :", record["status"])


# 2. Display all records

def display_records():

    print("\n--- All Collection Records ---")

    if not collections:
        print("No records available.")
        return

    for record in collections:
        print_record(record)

    print("-" * 45)


# 3. Search records by ID or area

def search_records():

    print("\n1. Search by ID")
    print("2. Search by Area")

    choice = input("Enter choice: ").strip()

    if choice == "1":

        record_id = input("Enter record ID: ").strip()

        record = find_record(record_id)

        if record:
            print_record(record)

        else:
            print("Record not found.")

    elif choice == "2":

        area = input("Enter area: ").strip().lower()

        matches = [
            record for record in collections
            if record["area"].lower() == area
        ]

        if matches:

            for record in matches:
                print_record(record)

        else:
            print("No records found.")

    else:
        print("Invalid choice.")


# 4. Update collection record

def update_record():

    record_id = input("Enter record ID: ").strip()

    record = find_record(record_id)

    if not record:
        print("Record not found.")
        return

    print_record(record)

    print("\n1. Area")
    print("2. Waste Type")
    print("3. Quantity")
    print("4. Date")
    print("5. Status")

    choice = input("Enter choice: ").strip()

    if choice == "1":

        area = input("Enter new area: ").strip()

        if not area:
            print("Area cannot be empty.")
            return

        record["area"] = area

    elif choice == "2":

        record["type"] = get_waste_type()

    elif choice == "3":

        new_quantity = get_quantity()

        # Ensure existing recycling quantity remains valid
        recycled_quantity = sum(
            r["quantity"] for r in recycling
            if r["id"].lower() == record_id.lower()
        )

        if new_quantity < recycled_quantity:
            print("Quantity cannot be less than the amount already recycled.")
            return

        record["quantity"] = new_quantity

    elif choice == "4":

        record["date"] = get_date()

    elif choice == "5":

        print("1. Pending")
        print("2. Completed")

        status = input("Enter choice: ").strip()

        if status == "1":
            record["status"] = "Pending"

        elif status == "2":
            record["status"] = "Completed"

        else:
            print("Invalid status.")
            return

    else:
        print("Invalid choice.")
        return

    save_collections()

    print("Record updated successfully!")


# 5. Display pending collections

def show_pending():

    pending_records = [
        record for record in collections
        if record["status"] == "Pending"
    ]

    if not pending_records:
        print("No pending collections.")
        return

    pending_areas = {}

    for record in pending_records:

        area = record["area"]

        if area not in pending_areas:
            pending_areas[area] = []

        pending_areas[area].append(record)

    for area, records in pending_areas.items():

        print("\nArea:", area)

        for record in records:

            print(
                "ID:", record["id"],
                "| Type:", record["type"],
                "| Quantity:", record["quantity"], "kg",
                "| Date:", record["date"]
            )


# 6. Waste-type-wise details

def waste_type_details():

    print("\n--- Waste-Type-Wise Details ---")

    if not collections:
        print("No records available.")
        return

    for waste_type in WASTE_TYPES:

        matching_records = [
            record for record in collections
            if record["type"] == waste_type
        ]

        total = sum(
            record["quantity"] for record in matching_records
        )

        print("\nWaste Type:", waste_type)
        print("Number of records:", len(matching_records))
        print("Total quantity:", total, "kg")

        for record in matching_records:

            print(
                record["area"],
                "-", record["quantity"], "kg",
                "-", record["status"]
            )


# =====================================================
# PART B - RECYCLING MANAGEMENT
# =====================================================

# 1. Add recycling record

def add_recycling():

    record_id = input("Enter Collection ID: ").strip()

    # Check for duplicate recycling record

    for record in recycling:

        if record["id"].lower() == record_id.lower():
            print("Recycling record already exists.")
            return

    # Find corresponding collection

    collection = find_record(record_id)

    if not collection:
        print("Collection ID not found.")
        return

    if collection["status"] != "Completed":
        print("Waste has not been collected yet.")
        return

    quantity = get_quantity()

    if quantity > collection["quantity"]:
        print("Recycled quantity cannot exceed collected quantity.")
        return

    data = {
        "id": collection["id"],
        "area": collection["area"],
        "type": collection["type"],
        "quantity": quantity
    }

    recycling.append(data)

    save_recycling()

    print("Recycling record added successfully!")


# 2. Classify waste

def classify_waste():

    waste_type = get_waste_type()

    if waste_type in RECYCLABLE:
        print(waste_type, "is recyclable.")

    else:
        print(waste_type, "is classified as organic/compostable.")


# 3. Calculate total recycled quantity

def total_recycled():

    total = sum(
        record["quantity"] for record in recycling
    )

    return total


# 4. Update recycling record

def update_recycling():

    if not recycling:
        print("No recycling records available. Add a recycling record first using option 7.")
        return

    record_id = input("Enter recycling record ID: ").strip()

    for record in recycling:

        if record["id"].lower() == record_id.lower():

            collection = find_record(record_id)

            if not collection:
                print("Corresponding collection not found.")
                return

            quantity = get_quantity()

            if quantity <= collection["quantity"]:

                record["quantity"] = quantity

                save_recycling()

                print("Recycling record updated!")

                return

            else:
                print("Invalid quantity.")
                return

    print("Recycling record not found.")


# 5. Calculate recycling percentage

def recycling_percentage():

    total = sum(
        record["quantity"]
        for record in collections
        if record["status"] == "Completed"
    )

    if total == 0:
        return 0

    return (total_recycled() / total) * 100


# 6. Maximum waste-generating area

def maximum_waste_area():

    areas = {}

    for record in collections:

        if record["quantity"]:

            area = record["area"]

            areas[area] = (
                areas.get(area, 0) + record["quantity"]
            )

    if not areas:
        print("No completed collection records.")
        return

    maximum = max(areas, key=areas.get)

    print("Maximum waste area:", maximum)
    print("Quantity:", areas[maximum], "kg")


# =====================================================
# PART C - ENVIRONMENTAL ANALYTICS
# =====================================================

def environmental_analytics(collections, recycling):

    completed = [
        r for r in collections
        if r["status"] == "Completed"
    ]

    if len(completed) == 0:
        print("No completed collection records found.")
        return

    area_total = {}
    area_recycled = {}
    type_count = {}

    total = 0
    recyclable = 0

    # Aggregate collection data

    for r in completed:

        area = r["area"]
        waste = r["type"]
        qty = r["quantity"]

        area_total[area] = area_total.get(area, 0) + qty

        total += qty

        type_count[waste] = type_count.get(waste, 0) + 1

        if waste in RECYCLABLE:
            recyclable += qty

    # Aggregate actual recycling data

    for r in recycling:

        area = r["area"]

        area_recycled[area] = (
            area_recycled.get(area, 0) + r["quantity"]
        )

    # 1. Top three waste-generating areas

    print("\n1. Top 3 waste-generating areas")

    top = sorted(
        area_total,
        key=area_total.get,
        reverse=True
    )

    for area in top[:3]:

        print(" ", area, "-", area_total[area], "kg")

    # 2. Total waste

    print("\n2. Total waste collected:", total, "kg")

    # 3. Most common waste category by record count

    common = max(type_count, key=type_count.get)

    print("\n3. Most common waste category:", common)

    # 4. Average waste per area

    average = total / len(area_total)

    print(
        "\n4. Average waste per area:",
        round(average, 2), "kg"
    )

    # 5. Recyclable vs other waste by category

    print("\n5. Recyclable waste:", recyclable, "kg")

    print(
        "   Organic/other waste:",
        total - recyclable, "kg"
    )

    # 6. Areas with low actual recycling rates

    print("\n6. Areas with low recycling rates")

    found = False

    for area in area_total:

        collected_qty = area_total[area]

        recycled_qty = area_recycled.get(area, 0)

        rate = recycled_qty / collected_qty * 100

        if rate < LOW_RATE:

            print(
                " ", area, "-",
                round(rate, 2), "%"
            )

            found = True

    if not found:
        print("   None")


# =====================================================
# PART D - FILE HANDLING
# =====================================================

def save_collections():

    with open("collections.csv", "w", newline="") as file:

        fields = [
            "id", "area", "type",
            "quantity", "date", "status"
        ]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(collections)


def save_recycling():

    with open("recycling.json", "w") as file:

        json.dump(recycling, file, indent=4)


def load_collections():

    try:
        with open("collections.csv", "r", newline="") as file:

            reader = csv.DictReader(file)
            records = list(reader)

            for record in records:
                record["quantity"] = float(record["quantity"])

            return records

    except FileNotFoundError:

        return [record.copy() for record in DEFAULT_COLLECTIONS]


def load_recycling():

    try:
        with open("recycling.json", "r") as file:

            return json.load(file)

    except FileNotFoundError:

        return []


# Load data when the program starts

collections = load_collections()
recycling = load_recycling()


# Load data when the program starts
collections = load_collections()
recycling = load_recycling()


# =====================================================
# PART D - REPORT GENERATION
# =====================================================

# 1. Area-wise report

def area_report():

    areas = {}

    for record in collections:

        if record["status"] == "Completed":

            area = record["area"]

            areas[area] = (
                areas.get(area, 0) + record["quantity"]
            )

    if not areas:
        print("No completed records.")
        return

    print("\n--- Area-Wise Report ---")

    for area, quantity in areas.items():

        print(area, ":", quantity, "kg")


# 2. Environmental performance report

def environmental_report():

    total = sum(
        record["quantity"]
        for record in collections
        if record["status"] == "Completed"
    )

    recycled_quantity = total_recycled()

    percentage = (
        recycled_quantity / total * 100
        if total > 0 else 0
    )

    print("\n--- Environmental Performance Report ---")

    print("Total waste collected:", total, "kg")

    print("Total recycled:", recycled_quantity, "kg")

    print(
        "Recycling percentage:",
        round(percentage, 2), "%"
    )

    environmental_analytics(collections, recycling)


# 3. Save environmental report

def save_report():

    total = sum(
        record["quantity"]
        for record in collections
        if record["status"] == "Completed"
    )

    recycled_quantity = total_recycled()

    percentage = (
        recycled_quantity / total * 100
        if total > 0 else 0
    )

    areas = {}

    for record in collections:

        if record["status"] == "Completed":

            area = record["area"]

            areas[area] = (
                areas.get(area, 0) + record["quantity"]
            )

    with open("environmental_report.txt", "w") as file:

        file.write("GREENCITY ENVIRONMENTAL REPORT\n")
        file.write("=" * 40 + "\n")

        file.write(
            f"Total waste collected: {total} kg\n"
        )

        file.write(
            f"Total recycled: {recycled_quantity} kg\n"
        )

        file.write(
            f"Recycling percentage: {percentage:.2f}%\n"
        )

        file.write("\nAREA-WISE REPORT\n")

        for area, quantity in areas.items():

            file.write(
                f"{area}: {quantity} kg\n"
            )

    print("Environmental report saved successfully!")


# =====================================================
# MAIN MENU
# =====================================================

def main():

    while True:

        print("\n======================================")
        print("       GREENCITY MANAGEMENT SYSTEM")
        print("======================================")

        print("\nPART A - COLLECTION MANAGEMENT")

        print("1. Add Collection Record")
        print("2. Display All Records")
        print("3. Search Records")
        print("4. Update Collection Record")
        print("5. Show Pending Collections")
        print("6. Waste-Type-Wise Details")

        print("\nPART B - RECYCLING MANAGEMENT")

        print("7. Add Recycling Record")
        print("8. Classify Waste")
        print("9. Total Recycled Quantity")
        print("10. Update Recycling Record")
        print("11. Recycling Percentage")
        print("12. Maximum Waste-Generating Area")

        print("\nPART C - ENVIRONMENTAL ANALYTICS")

        print("13. Environmental Analytics")

        print("\nPART D - REPORTS")

        print("14. Area-Wise Report")
        print("15. Environmental Performance Report")
        print("16. Save Environmental Report")

        print("\n17. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_record()

        elif choice == "2":
            display_records()

        elif choice == "3":
            search_records()

        elif choice == "4":
            update_record()

        elif choice == "5":
            show_pending()

        elif choice == "6":
            waste_type_details()

        elif choice == "7":
            add_recycling()

        elif choice == "8":
            classify_waste()

        elif choice == "9":
            print(
                "Total recycled:",
                total_recycled(), "kg"
            )

        elif choice == "10":
            update_recycling()

        elif choice == "11":
            print(
                "Recycling percentage:",
                round(recycling_percentage(), 2),
                "%"
            )

        elif choice == "12":
            maximum_waste_area()

        elif choice == "13":
            environmental_analytics(collections, recycling)

        elif choice == "14":
            area_report()

        elif choice == "15":
            environmental_report()

        elif choice == "16":
            save_report()

        elif choice == "17":

            save_collections()
            save_recycling()

            print("All records saved successfully!")
            print("Thank you for using GreenCity!")

            break

        else:
            print("Invalid choice. Please try again.")


# =====================================================
# START PROGRAM
# =====================================================
def start_program():
    main()


start_program()