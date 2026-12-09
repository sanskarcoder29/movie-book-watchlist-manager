"""Main menu and user interaction module."""

import builtins

from modules.voice_assistant import voice_input as input, voice_print as print


def display_menu(speak_menu=True):
    """Display all menu options and optionally speak them with TTS.

    speak_menu=True  : print and speak every menu line.
    speak_menu=False : print menu lines silently; NVDA/screen readers can
                       still read the visible text.
    """
    menu_print = print if speak_menu else builtins.print
    menu_print("\nMovie & Book Watchlist Manager")
    menu_print("1. Add Movie or Book")
    menu_print("2. View All Records")
    menu_print("3. Search by Title")
    menu_print("4. Filter by Genre")
    menu_print("5. Filter by Type")
    menu_print("6. Update Record")
    menu_print("7. Delete Record")
    menu_print("8. View Top-Rated Records")
    menu_print("9. View Collection Statistics")
    menu_print("10. Exit")


def get_menu_choice():
    """Ask for a valid menu choice; accept 'exit' as a shortcut for option 10."""
    while True:
        user_input = input("Enter your choice (1-10, or type exit): ").strip().lower()

        if user_input in ("exit", "quit"):
            return 10

        if user_input == "":
            print("Empty input. Enter a number from 1 to 10, or type exit.")
            continue

        try:
            choice = int(user_input)
        except ValueError:
            print("Wrong input. Enter numbers only, or type exit to close.")
            continue

        if 1 <= choice <= 10:
            return choice
        print("Wrong choice. Enter a number between 1 and 10.")


if __name__ == "__main__":
    while True:
        display_menu()
        option = get_menu_choice()
        print("You selected:", option)
        if option == 10:
            print("Exiting...")
            break
