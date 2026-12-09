# Main application for Movie & Book Watchlist Manager

from modules.core_operations import (
    add_entry,
    update_entry,
    delete_entry,
    show_top_rated
)

from modules.search_filter import (
    search_by_title,
    filter_by_genre,
    filter_by_type,
    get_unique_genres
)

from modules.statistics import (
    display_all_entries,
    show_statistics
)

from modules.menu import display_menu, get_menu_choice

from modules.voice_assistant import (
    initialize_voice_assistant,
    speak,
    stop_voice_assistant,
    voice_input as input,
    voice_print as print
)


def configure_voice_assistance():
    """Configure voice output and the repeated-menu speech preference.

    Returns a tuple: (voice_enabled, speak_menu_every_time).
    When repeated menu speech is disabled, the menu is spoken on its first
    display only. Input prompts and operation messages remain spoken.
    """
    while True:
        answer = input("Enable voice assistance? (yes/no): ").strip().lower()

        if answer in ("yes", "y"):
            if not initialize_voice_assistant():
                print("Voice assistance could not start. Continuing in text-only mode.")
                return False, False

            print("Voice assistance is enabled.")
            speak("Welcome to Movie and Book Watchlist Manager.")

            while True:
                menu_answer = input(
                    "Speak all 10 menu options every time? (yes/no): "
                ).strip().lower()

                if menu_answer in ("yes", "y"):
                    print("The full menu will be spoken every time.")
                    return True, True

                if menu_answer in ("no", "n"):
                    speak(
                        "The full menu will be spoken only the first time. "
                        "Input prompts and operation messages will still be spoken."
                    )
                    return True, False

                print("Please enter yes or no.")

        if answer in ("no", "n"):
            print("Voice assistance is disabled. Continuing in text-only mode.")
            return False, False

        print("Please enter yes or no.")

def load_watchlist():
    """Load saved movie and book records from watchlist.txt."""
    watchlist = {}

    try:
        with open("watchlist.txt", "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                if line == "":
                    continue

                fields = line.split("|")

                if len(fields) != 5:
                    print("Skipping invalid record on line", line_number)
                    continue

                title, entry_type, genre, status, rating_text = fields

                title = title.strip()
                entry_type = entry_type.strip().title()
                genre = genre.strip()
                status = status.strip().title()

                if title == "" or genre == "":
                    print("Skipping incomplete record on line", line_number)
                    continue

                if entry_type not in ("Movie", "Book"):
                    print("Skipping record with invalid type on line", line_number)
                    continue

                if status not in ("To Start", "In Progress", "Completed"):
                    print("Skipping record with invalid status on line", line_number)
                    continue

                try:
                    rating = int(rating_text.strip())
                except ValueError:
                    print("Skipping record with invalid rating on line", line_number)
                    continue

                if status == "To Start":
                    if rating != 0:
                        print("Skipping invalid To Start rating on line", line_number)
                        continue
                elif rating < 1 or rating > 10:
                    print("Skipping out-of-range rating on line", line_number)
                    continue

                duplicate_found = False
                for saved_title in watchlist:
                    if saved_title.strip().lower() == title.lower():
                        duplicate_found = True
                        break

                if duplicate_found:
                    print("Skipping duplicate title on line", line_number)
                    continue

                watchlist[title] = {
                    "type": entry_type,
                    "genre": genre,
                    "status": status,
                    "rating": rating
                }

        if watchlist:
            print("Loaded", len(watchlist), "record(s) from watchlist.txt.")
        else:
            print("No saved records found. Your watchlist is empty.")

    except FileNotFoundError:
        print("watchlist.txt was not found. Starting with an empty watchlist.")
    except (OSError, UnicodeError) as error:
        print("Could not read watchlist.txt:", error)
        return None

    return watchlist


def save_watchlist(watchlist):
    """Save all movie and book records to watchlist.txt."""
    lines = []

    for title, details in watchlist.items():
        entry_type = details["type"]
        genre = details["genre"]
        status = details["status"]
        rating = details["rating"]

        # The vertical bar is the field separator in the text file.
        if "|" in title or "|" in genre:
            print("Could not save: title or genre contains the | separator.")
            return False

        line = f"{title}|{entry_type}|{genre}|{status}|{rating}"
        lines.append(line)

    try:
        with open("watchlist.txt", "w", encoding="utf-8") as file:
            for line in lines:
                file.write(line + "\n")

        print("Watchlist saved successfully.")
        return True

    except OSError as error:
        print("Could not save watchlist.txt:", error)
        return False


def main():
    """Run the main menu and connect all project modules."""
    voice_enabled, speak_menu_every_time = configure_voice_assistance()
    watchlist = load_watchlist()

    if watchlist is None:
        print("The application will close to protect your saved data.")
        stop_voice_assistant()
        return

    first_menu_display = True

    try:
        while True:
            # Always display the menu as text. In quick voice mode, pyttsx3
            # speaks the full menu only on the first display.
            announce_menu = voice_enabled and (
                speak_menu_every_time or first_menu_display
            )
            display_menu(speak_menu=announce_menu)
            first_menu_display = False

            # The choice prompt remains spoken whenever voice assistance is on.
            choice = get_menu_choice()

            if choice == 1:
                previous_watchlist = {
                    title: details.copy()
                    for title, details in watchlist.items()
                }
                add_entry(watchlist)

                if watchlist != previous_watchlist:
                    save_watchlist(watchlist)

            elif choice == 2:
                display_all_entries(watchlist)

            elif choice == 3:
                title = input("Enter the title to search: ").strip()
                search_by_title(watchlist, title)

            elif choice == 4:
                available_genres = get_unique_genres(watchlist)

                if available_genres:
                    print("Available genres:")
                    for genre in sorted(available_genres):
                        print("-", genre)

                    selected_genre = input("Enter the genre to filter: ").strip()
                    filter_by_genre(watchlist, selected_genre)

            elif choice == 5:
                entry_type = input("Enter type (Movie or Book): ").strip()
                filter_by_type(watchlist, entry_type)

            elif choice == 6:
                previous_watchlist = {
                    title: details.copy()
                    for title, details in watchlist.items()
                }
                update_entry(watchlist)

                if watchlist != previous_watchlist:
                    save_watchlist(watchlist)

            elif choice == 7:
                previous_watchlist = {
                    title: details.copy()
                    for title, details in watchlist.items()
                }
                delete_entry(watchlist)

                if watchlist != previous_watchlist:
                    save_watchlist(watchlist)

            elif choice == 8:
                show_top_rated(watchlist)

            elif choice == 9:
                show_statistics(watchlist)

            elif choice == 10:
                save_watchlist(watchlist)
                print("Thank you for using Movie & Book Watchlist Manager. Goodbye!")
                break

    except (EOFError, KeyboardInterrupt):
        print("\nApplication interrupted. Saving your watchlist before closing.")
        save_watchlist(watchlist)

    finally:
        stop_voice_assistant()

if __name__ == "__main__":
    main()
