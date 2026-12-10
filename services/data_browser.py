from database import get_records
from models import Record


def data_browser():
    while True:
        try:
            print("Search & View")
            print("1. View all record")
            print("2. Search for records")
            print("3. Go back")
            user_action = input("Enter a number from Search & View List: ").strip()

            if user_action != "1" and user_action != "2" and user_action != "3":
                raise ValueError("Please enter a num")

            records = get_records()

            if not records or len(records) == 0:
                print("No records found!")
                continue

            if user_action == "1":
                print("**All Records**")
                for index, record in enumerate(records):
                    rd = Record(
                        record[0], record[1], record[5], record[2], record[3], record[4]
                    )

                    print(
                        f"{index + 1}.ID: {rd.get_id()} | Device ID: {rd.get_device_id()} | Timestamp: {rd.timestamp} | Humidity: {rd.humidity}% RH | Pressure: {rd.pressure}hPa | Temperature: {rd.temperature}°C\n"
                    )

            elif user_action == "2":
                user_input = (
                    input(
                        "Enter your search query (id, device id, temperature, humidity, pressure): "
                    )
                    .strip()
                    .lower()
                )

                if user_input == "":
                    raise ValueError("Please enter a search query!")

                found_records = []

                for item in records:
                    if user_input in str(item).lower():
                        found_records.append(item)

                if len(found_records) == 0:
                    print("0 Records Found!")
                    continue

                print(f"**{len(found_records)} records found**")
                for index, found_record in enumerate(found_records):
                    rec = Record(
                        found_record[0],
                        found_record[1],
                        found_record[5],
                        found_record[2],
                        found_record[3],
                        found_record[4],
                    )

                    print(
                        f"{index + 1}.ID: {rec.get_id()} | Device ID: {rec.get_device_id()} | Timestamp: {rec.timestamp} | Humidity: {rec.humidity}% RH | Pressure: {rec.pressure}hPa | Temperature: {rec.temperature}°C\n"
                    )

            elif user_action == "3":
                break

        except ValueError as ve:
            print("Value Error:", ve)
        except TypeError as te:
            print("Type Error:", te)
