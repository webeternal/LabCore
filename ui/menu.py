from psycopg2 import Error as PsycopgError

from services import (
    add_device,
    add_record,
    csv_importer,
    data_browser,
    data_generator,
    delete_device,
    evaluate_devices,
    export_report,
    statistical_analysis,
    update_device,
    validate_data,
    view_devices,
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


def data_validation():
    _, invalid_df, summary = validate_data()

    print("**Data Validation**")
    print(f"Total Records   : {summary['total']}")
    print(f"Valid Records   : {summary['valid']}")
    print(f"Invalid Records : {summary['invalid']} ({summary['invalid_pct']}%)")
    print("1. Show Invalid Records & Reasons")
    print("2. Go Back")

    while True:
        try:
            user_input = input("Enter a number from Data Validation list: ").strip()

            if user_input == "1":
                if invalid_df.empty:
                    print("No invalid records found.")
                else:
                    print(
                        invalid_df[
                            ["id", "device_id", "timestamp", "error_reason"]
                        ].to_string(index=False)
                    )
            elif user_input == "2":
                break
            else:
                raise ValueError()

        except ValueError:
            print("Please enter a number from the list!")


def statistical_analysis_menu():
    print("**Statistical Analysis**")
    print("1. All Devices")
    print("2. Specific Device")
    print("3. Go Back")

    while True:
        try:
            user_input = input(
                "Enter a number from Statistical Analysis list: "
            ).strip()

            if user_input == "1":
                stats_df = statistical_analysis()
                if stats_df.empty:
                    print("No valid data available for statistical analysis.")
                else:
                    print(stats_df.to_string())
            elif user_input == "2":
                dev_id = input("Enter Device ID: ").strip()
                if not dev_id:
                    print("Device ID cannot be empty!")
                    continue
                stats_df = statistical_analysis(dev_id)
                if stats_df.empty:
                    print(f"No valid data available for device '{dev_id}'.")
                else:
                    print(stats_df.to_string())
            elif user_input == "3":
                break
            else:
                raise ValueError()

        except ValueError:
            print("Please enter a number from the list!")


def device_evaluation():
    print("**Device Evaluation**")
    eval_df, best, worst = evaluate_devices()

    if eval_df.empty:
        print("No records available to evaluate devices.")
        return

    print(eval_df.to_string(index=False))
    print(f"Best Performing Device  : {best}")
    print(
        "Worst Performing Device : "
        f"{worst if worst is not None else 'N/A (only one device)'}"
    )


def export_report_menu():
    print("**Export Report**")
    path = (
        input("Enter output filename (default: lab_report.txt): ").strip()
        or "lab_report.txt"
    )

    try:
        saved_path = export_report(path)
        print(f"Report saved to '{saved_path}'.")
    except OSError as e:
        print(f"Failed to export report: {e}")


def menu():
    try:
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
                    data_validation()
                elif user_input == "6":
                    statistical_analysis_menu()
                elif user_input == "7":
                    device_evaluation()
                elif user_input == "8":
                    export_report_menu()
                elif user_input == "9":
                    print("End of program!")
                    break
                else:
                    raise ValueError()
            except ValueError:
                print("Please Enter a number from the list")

    except PsycopgError as error:
        print(f"\nDatabase error: {error}")
        print("Check that PostgreSQL is running and the PG* connection settings are correct.")
    except KeyboardInterrupt:
        print("\nExiting LabCore.")
