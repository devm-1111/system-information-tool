import json
import os

from system_info import get_system_info, save_to_json


REPORT_FILE = "system_info.json"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress Enter to continue...")


def generate_report():
    info = get_system_info()

    print("\n==============================")
    print(" System Information")
    print("==============================\n")

    for key, value in info.items():
        print(f"{key:<19}: {value}")

    save_to_json(info)

    print("\nInformation exported to system_info.json")


def view_report():
    if not os.path.exists(REPORT_FILE):
        print("\nNo report found.")
        return

    with open(REPORT_FILE, "r") as file:
        info = json.load(file)

    print("\n==============================")
    print(" Saved Report")
    print("==============================\n")

    for key, value in info.items():
        print(f"{key:<19}: {value}")


def delete_report():
    if not os.path.exists(REPORT_FILE):
        print("\nNo report found.")
        return

    answer = input("\nAre you sure you want to delete the report? (y/n): ").lower()

    if answer == "y":
        os.remove(REPORT_FILE)
        print("Report deleted.")
    else:
        print("Operation cancelled.")


def menu():
    while True:
        clear_screen()

        print("==============================")
        print(" System Information Tool v1.2")
        print("==============================")
        print("1. Generate system report")
        print("2. View last report")
        print("3. Delete report")
        print("4. Exit")

        option = input("\nSelect an option: ")

        clear_screen()

        if option == "1":
            generate_report()
            pause()

        elif option == "2":
            view_report()
            pause()

        elif option == "3":
            delete_report()
            pause()

        elif option == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")
            pause()


if __name__ == "__main__":
    menu()