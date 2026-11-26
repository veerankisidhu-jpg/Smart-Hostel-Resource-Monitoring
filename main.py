
# Smart Hostel Resource Monitoring System

# Resource rates
ELECTRICITY_RATE = 8.0       # Rs. per kWh
WATER_RATE = 0.05            # Rs. per litre

# Consumption thresholds per room
ELECTRICITY_THRESHOLD = 150  # kWh
WATER_THRESHOLD = 500        # Litres


# Hostel data: Floor -> Room -> Resource consumption
hostel_data = {
    "Floor 1": {
        "Room 101": {"electricity": 120, "water": 400},
        "Room 102": {"electricity": 180, "water": 550},
        "Room 103": {"electricity": 140, "water": 450}
    },

    "Floor 2": {
        "Room 201": {"electricity": 200, "water": 600},
        "Room 202": {"electricity": 160, "water": 480},
        "Room 203": {"electricity": 130, "water": 520}
    },

    "Floor 3": {
        "Room 301": {"electricity": 100, "water": 350},
        "Room 302": {"electricity": 170, "water": 510},
        "Room 303": {"electricity": 150, "water": 490}
    }
}


def calculate_room_charges(electricity, water):
    electricity_charge = electricity * ELECTRICITY_RATE
    water_charge = water * WATER_RATE

    total_charge = electricity_charge + water_charge

    return electricity_charge, water_charge, total_charge


def monitor_hostel():
    total_electricity = 0
    total_water = 0
    total_hostel_charge = 0

    floor_summary = {}

    print("=" * 70)
    print("             SMART HOSTEL RESOURCE MONITORING")
    print("=" * 70)

    # Analyse each floor
    for floor, rooms in hostel_data.items():

        floor_electricity = 0
        floor_water = 0
        floor_charge = 0

        print(f"\n{floor}")
        print("-" * 70)

        # Analyse each room
        for room, resources in rooms.items():

            electricity = resources["electricity"]
            water = resources["water"]

            electricity_charge, water_charge, total_charge = (
                calculate_room_charges(electricity, water)
            )

            floor_electricity += electricity
            floor_water += water
            floor_charge += total_charge

            # Check consumption thresholds
            violations = []

            if electricity > ELECTRICITY_THRESHOLD:
                violations.append("High Electricity")

            if water > WATER_THRESHOLD:
                violations.append("High Water")

            # Display room information
            print(f"\nRoom: {room}")
            print(f"Electricity: {electricity} kWh")
            print(f"Water: {water} litres")
            print(f"Electricity Charge: Rs. {electricity_charge:.2f}")
            print(f"Water Charge: Rs. {water_charge:.2f}")
            print(f"Total Room Charge: Rs. {total_charge:.2f}")

            if violations:
                print("THRESHOLD VIOLATION:", ", ".join(violations))
            else:
                print("Status: Normal Consumption")

        # Store floor totals
        floor_summary[floor] = {
            "electricity": floor_electricity,
            "water": floor_water,
            "charge": floor_charge
        }

        total_electricity += floor_electricity
        total_water += floor_water
        total_hostel_charge += floor_charge

    # Display floor-wise comparison
    print("\n" + "=" * 70)
    print("                 FLOOR-WISE RESOURCE SUMMARY")
    print("=" * 70)

    for floor, summary in floor_summary.items():

        electricity = summary["electricity"]
        water = summary["water"]
        charge = summary["charge"]

        # Calculate floor utilization percentages
        electricity_utilization = (
            electricity / total_electricity
        ) * 100 if total_electricity > 0 else 0

        water_utilization = (
            water / total_water
        ) * 100 if total_water > 0 else 0

        print(f"\n{floor}")
        print(f"Electricity: {electricity} kWh")
        print(f"Water: {water} litres")
        print(f"Total Charges: Rs. {charge:.2f}")
        print(
            f"Electricity Utilization: "
            f"{electricity_utilization:.2f}%"
        )
        print(
            f"Water Utilization: "
            f"{water_utilization:.2f}%"
        )

    # Overall hostel report
    print("\n" + "=" * 70)
    print("                 HOSTEL TOTAL SUMMARY")
    print("=" * 70)

    print(f"Total Electricity: {total_electricity} kWh")
    print(f"Total Water: {total_water} litres")
    print(f"Total Hostel Charges: Rs. {total_hostel_charge:.2f}")

    # Identify highest-consuming floor
    highest_electricity_floor = max(
        floor_summary,
        key=lambda floor: floor_summary[floor]["electricity"]
    )

    highest_water_floor = max(
        floor_summary,
        key=lambda floor: floor_summary[floor]["water"]
    )

    print(
        "Highest Electricity Consumption:",
        highest_electricity_floor
    )

    print(
        "Highest Water Consumption:",
        highest_water_floor
    )

    print("=" * 70)


# Main program
monitor_hostel()
