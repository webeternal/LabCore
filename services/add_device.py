import uuid
from datetime import datetime, timezone

from models.device import LabSensorDevice


def add_device():
    while True:
        try:
            name = input("Enter device name: ").strip()
            status = input("Enter device status: ").strip()
            location = input("Enter device location: ").strip()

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
