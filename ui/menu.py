def menu():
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
    
    
    while True:
        try:
            user_input = input("Enter a number from the list: ").strip()
            
            if user_input == "1":
                pass
            elif user_input == "2":
                pass
            elif user_input == "3":
                pass
            elif user_input == "4":
                pass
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