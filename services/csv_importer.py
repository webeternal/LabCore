import csv
import uuid
from pathlib import Path

from models import Record


def csv_importer():
    while True:
        try:
            filename = input("Please enter the file name you want to import (print 0 to go back): ").strip()
            
            if filename == "0":
                break
            
            if not filename:
                raise ValueError("Empty filename is not acceptable!")
            
            csv_path = Path(__file__).resolve().parent / f"../data/{filename}"

            with open(csv_path, "r", newline="") as file:
                reader = csv.DictReader(file)

                file_titles = reader.fieldnames
                titles = [
                    "device_id",
                    "timestamp",
                    "humidity",
                    "temperature",
                    "pressure",
                ]

                if not file_titles:
                    raise ValueError("File does not have the required columns!")

                if titles != file_titles:
                    raise ValueError(
                        "File structure does not match (device_id, timestamp, humidity, temperature, pressure) columns!"
                    )

                for row in reader:
                    if not row:
                        raise ValueError("There are no records inside the file!")

                    new_record = Record(
                        str(uuid.uuid4()),
                        row["device_id"],
                        row["timestamp"],
                        row["humidity"],
                        row["temperature"],
                        row["pressure"],
                    )

                    new_record.create_record()

            print(f"All the records from {filename} file added to database!")
            break

        except FileNotFoundError:
            print(
                "File Not Found Error: There is no file with this name. Check the path!"
            )
        except PermissionError:
            print("Permission Error: You don't have permission to access this file!")
        except ValueError as ve:
            print("Value Error:", ve)
