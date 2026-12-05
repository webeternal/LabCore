from datetime import datetime


def add_record():
    while True:
        try:
            timestamp = input(
                "Enter the date and time of the reading (format: 2026-12-24 14:30:00): "
            ).strip()
            humidity = input("Enter humidity (%): ").strip()
            temperature = input("Enter temperature (°C)").strip()
            pressure = input("Enter pressure (bar)").strip()

            datetime.fromisoformat(timestamp)

            break
        except ValueError as ve:
            print("Value Error:", ve)
        except TypeError as te:
            print("Type Error:", te)
