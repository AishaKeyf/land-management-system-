from service.auth import login,change_password
from service.owner import register_owner, view_owners
from service.land import (
    register_land,
    view_lands,
    search_land,
    update_land,
    delete_land,
    transfer_ownership,
    view_transfer_history,
    generate_report
)


def admin_menu():
    while True:
        print("""
        ===== ADMIN PANEL =====

        1. Register Owner
        2. Register Land
        3. Update Land
        4. Delete Land
        5. Transfer Ownership
        6. Generate Report
        7. Change Password
        8. Logout
        """)

        choice = input("Choose option: ")

        if choice == "1":
            register_owner()

        elif choice == "2":
            register_land()

        elif choice == "3":
            update_land()

        elif choice == "4":
            delete_land()

        elif choice == "5":
            transfer_ownership()

        elif choice == "6":
            generate_report()

        elif choice == "7":
            change_password()

        elif choice == "8":
            break

        else:
            print("Invalid option")


def guest_menu():
    while True:
        print("""
             ===== USER PANEL =====

             1. View Owners
             2. View Lands
             3. Search Land
             4. View Transfer History
             5. Back"""
            )

        choice = input("Choose option: ")

        if choice == "1":
            view_owners()

        elif choice == "2":
            view_lands()

        elif choice == "3":
            search_land()

        elif choice == "4":
            view_transfer_history()

        elif choice == "5":
            break

        else:
            print("Invalid option")


def main():
    while True:
        print("""
        ===== LAND MANAGEMENT SYSTEM =====

        1. Admin Login
        2. Guest Access
        3. Exit
        """)

        choice = input("Choose option: ")

        if choice == "1":
            if login():
                admin_menu()

        elif choice == "2":
            guest_menu()

        elif choice == "3":
            print("Hmmm, Now you gonna leave!! BYE...")
            break

        else:
            print("Invalid option")


main()