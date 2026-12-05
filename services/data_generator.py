import random
import uuid
from datetime import datetime, timezone

from models import LabSensorDevice, Record


def data_generator():
    try:
        device1 = LabSensorDevice(
            str(uuid.uuid4()),
            "Nemesis",
            datetime.now(timezone.utc),
            "Top Floor",
            "Active",
        )
        device2 = LabSensorDevice(
            str(uuid.uuid4()),
            "Kraken",
            datetime.now(timezone.utc),
            "Main Lab",
            "Active",
        )
        device3 = LabSensorDevice(
            str(uuid.uuid4()),
            "Frankenstein",
            datetime.now(timezone.utc),
            "Basement",
            "Active",
        )

        device1.create_device()
        device2.create_device()
        device3.create_device()

        print("3 devices added successfully!")

        invalid_pressure = [
            "ERROR",
            "",
            "N/A",
            random.randint(0, 299),
            random.randint(1101, 2000),
        ]
        invalid_humidity = [
            "ERROR",
            "",
            "N/A",
            random.randint(-100, -41),
            random.randint(86, 200),
        ]
        invalid_temperature = [
            "ERROR",
            "",
            "N/A",
            random.randint(-100, -1),
            random.randint(101, 200),
        ]
        chance = random.randint(10, 25) / 100

        for device_id in [device1.get_id(), device2.get_id(), device3.get_id()]:
            for _ in range(67):
                rand_num = random.random()
                if rand_num < chance and random.randint(1, 3) == 1:
                    new_record = Record(
                        str(uuid.uuid4()),
                        device_id,
                        datetime.now(timezone.utc),
                        invalid_humidity[random.randint(0, 4)],
                        random.randint(-40, 85),
                        random.randint(300, 1100),
                    )
                    new_record.create_record()

                elif rand_num < chance and random.randint(1, 3) == 2:
                    new_record = Record(
                        str(uuid.uuid4()),
                        device_id,
                        datetime.now(timezone.utc),
                        random.randint(0, 100),
                        invalid_temperature[random.randint(0, 4)],
                        random.randint(300, 1100),
                    )
                    new_record.create_record()

                elif rand_num < chance and random.randint(1, 3) == 3:
                    new_record = Record(
                        str(uuid.uuid4()),
                        device_id,
                        datetime.now(timezone.utc),
                        random.randint(0, 100),
                        random.randint(-40, 85),
                        invalid_pressure[random.randint(0, 4)],
                    )
                    new_record.create_record()

                else:
                    new_record = Record(
                        str(uuid.uuid4()),
                        device_id,
                        datetime.now(timezone.utc),
                        random.randint(0, 100),
                        random.randint(-40, 85),
                        random.randint(300, 1100),
                    )
                    new_record.create_record()

        print("200+ records created successfully!")

    except (ValueError, TypeError) as err:
        print("Error in Data Generation:", err)
