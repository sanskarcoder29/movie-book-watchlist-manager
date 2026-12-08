from modules.voice_assistant import voice_input as input, voice_print as print


# Main Menu and User Interaction module

def display_menu():
    # Show project name and all 10 menu options
    print("\nMovie & Book Watchlist Manager")
    print("1. Add Movie or Book")
    print("2. View All Records")
    print("3. Search by Title")
    print("4. Filter by Genre")
    print("5. Filter by Type")
    print("6. Update Record")
    print("7. Delete Record")
    print("8. View Top-Rated Records")
    print("9. View Collection Statistics")
    print("10. Exit")


def get_menu_choice():
    # Keep asking until user enters a valid number from 1 to 10
    while True:
        user_input = input("Enter your choice (1-10): ").strip()

        if user_input == "":
            print("Empty input. Enter a number from 1 to 10.")
            continue

        try:
            choice = int(user_input)
        except ValueError:
            print("Wrong input. Enter numbers only.")
            continue

        if 1 <= choice <= 10:
            return choice
        print("Wrong choice. Enter a number between 1 and 10.")


# Test code runs only when this file is executed directly.
if __name__ == "__main__":
    while True:
        display_menu()
        option = get_menu_choice()
        print("You selected:", option)
        if option == 10:
            print("Exiting...")
            break
