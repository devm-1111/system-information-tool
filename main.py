from system_info import get_system_info, save_to_json


def main():

    info = get_system_info()

    print("\n==============================")
    print(" System Information Tool")
    print("==============================\n")

    for key, value in info.items():
        print(f"{key:<18}: {value}")

    save_to_json(info)

    print("\nInformation exported to system_info.json")


if __name__ == "__main__":
    main()