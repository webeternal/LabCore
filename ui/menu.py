from services import (
    add_device,
    delete_device,
    update_device,
    view_devices,
    add_record,
    data_generator,
    csv_importer,
    data_browser,
)


def device_management():
    print("**Device Management**")
    print("1. View Devices")
    print("2. Add Device")
    print("3. Update Device")
    print("4. Delete Device")
    print("5. Go back")

    while True:
        try:
            user_input = input("Enter a number from Device Management list: ").strip()

            if user_input == "1":
                view_devices()
            elif user_input == "2":
                add_device()
            elif user_input == "3":
                update_device()
            elif user_input == "4":
                delete_device()
            elif user_input == "5":
                break
            else:
                raise ValueError()

        except ValueError:
            print("Please enter a number from the list!")


def generate_data():
    print("**Generate Data**")
    print("1. Manual")
    print("2. Automatic (3 devices & 200+ records)")
    print("3. Go Back")

    while True:
        try:
            user_input = input("Enter a number from Generate Data list: ").strip()

            if user_input == "1":
                add_record()
            elif user_input == "2":
                data_generator()
            elif user_input == "3":
                break
            else:
                raise ValueError()

        except ValueError:
            print("Please enter a number from the list")


def menu():
    while True:
        print("===Welcome to LabCore===")
        print("1. Device Management")
        print("2. Generate Data")
        print("3. Import Data")
        print("4. View & Search Data")
        print("5. Data Validation")
        print("6. Statistical Analysis")
        print("7. Device Evaluation")
        print("8. Export Report")
        print("9. Exit")

        try:
            user_input = input("Enter a number from the list: ").strip()

            if user_input == "1":
                device_management()
            elif user_input == "2":
                generate_data()
            elif user_input == "3":
                csv_importer()
            elif user_input == "4":
                data_browser()
            elif user_input == "5":
                pass
            elif user_input == "6":
                pass
            elif user_input == "7":
                pass
            elif user_input == "8":
                pass
            elif user_input == "9":
                print("End of program!")
                break
            else:
                raise ValueError()

        except ValueError:
            print("Please Enter a number from the list")
