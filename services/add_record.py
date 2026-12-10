import uuid
from datetime import datetime

from database import get_devices
from models import Record


def add_record():
    while True:
        try:
            devices = get_devices()

            if not devices or len(devices) < 3:
                print(
                    "Not enough devices. You must have at least 3 devices. Please add more!"
                )
                return

            print("Which device would you like to add a record for:")
            indexes = []
            for index, device in enumerate(devices):
                indexes.append(index)
                print(f"{index + 1}.Name: {device[1]}, ID: {device[0]}")
            print(f"{len(indexes) + 1}.Go back")

            chosen_device_index = input(
                "Type the number for the device from the list: "
            ).strip()
            
            if chosen_device_index == str(len(indexes) + 1):
                break

            if (int(chosen_device_index) - 1) not in indexes:
                raise ValueError("Please enter a valid number from the list")

            chosen_device = devices[int(chosen_device_index) - 1]

            print("----------------------------------------------------------")

            timestamp = input(
                "Enter the date and time of the reading (format: 2026-12-24 14:30:00): "
            ).strip()
            humidity = input("Enter humidity (%): ").strip()
            temperature = input("Enter temperature (°C): ").strip()
            pressure = input("Enter pressure (hPa): ").strip()

            datetime.fromisoformat(timestamp)

            record = Record(
                str(uuid.uuid4()),
                chosen_device[0],
                timestamp,
                humidity,
                temperature,
                pressure,
            )

            record.create_record()

            print("Record created successfully!")

            break
        except ValueError as ve:
            print("Value Error:", ve)
        except TypeError as te:
            print("Type Error:", te)
