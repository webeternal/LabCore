import uuid
from datetime import datetime, timezone

from database import get_devices
from models.device import LabSensorDevice


def add_device():
    while True:
        try:
            name = input("Enter device name (print 0 to go back): ").strip()
            if name == "0":
                break
            status = input("Enter device status (print 0 to go back): ").strip()
            if status == "0":
                break
            location = input("Enter device location (print 0 to go back): ").strip()
            if location == "0":
                break

            if not name or not status or not location:
                raise ValueError("Please fill all the inputs!")

            device_id = str(uuid.uuid4())
            created_at = datetime.now(timezone.utc)

            device = LabSensorDevice(device_id, name, created_at, location, status)

            device.create_device()

            print("Device added successfully!")

            break

        except ValueError as ve:
            print("Value Error:", ve)


def update_device():
    while True:
        try:
            devices = get_devices()

            if not devices:
                print("No devices found. Please add more!")
                return

            print("Which device would you like to edit:")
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

            print("*Enter the new value or leave empty to skip*")
            name = input("Enter device name: ").strip() or chosen_device[1]
            status = input("Enter device status: ").strip() or chosen_device[2]
            location = input("Enter device location: ").strip() or chosen_device[3]

            if (
                name == chosen_device[1]
                and status == chosen_device[2]
                and location == chosen_device[3]
            ):
                raise ValueError("Please edit at least one value!")

            device = LabSensorDevice(
                chosen_device[0], name, chosen_device[4], location, status
            )

            device.update_device()

            print("Device updated successfully!")

            break

        except ValueError as ve:
            print("Value Error:", ve)
            break


def delete_device():
    while True:
        try:
            devices = get_devices()

            if not devices:
                print("No devices found. Please add more!")
                return

            print("Which device would you like to remove:")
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

            device = LabSensorDevice(
                chosen_device[0],
                chosen_device[1],
                chosen_device[4],
                chosen_device[3],
                chosen_device[2],
            )

            device.delete_device()

            print("Device removed successfully!")

            break

        except ValueError as ve:
            print("Value Error:", ve)


def view_devices():
    try:
        devices = get_devices()

        if not devices:
            raise ValueError("No devices found. Please add more!")

        for index, dev in enumerate(devices):
            labDevice = LabSensorDevice(
                dev[0],
                dev[1],
                dev[4],
                dev[3],
                dev[2],
            )

            print(
                f"{index + 1}.ID: {labDevice.get_id()} | Name: {labDevice.get_name()} | Status: {labDevice.status} | Location: {labDevice.location} | Created At: {labDevice.get_created_at().strftime('%Y-%m-%d %H:%M:%S.%f')}"
            )

    except ValueError as ve:
        print("Value Error:", ve)
