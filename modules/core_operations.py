from modules.voice_assistant import voice_input as input, voice_print as print


def find_title(watchlist, name):
    """Find a saved title ignoring extra spaces and letter case."""
    for old_title in watchlist:
        if old_title.strip().lower() == name.strip().lower():
            return old_title
    return ""


def get_valid_status():
    """Ask the user for a valid status."""
    status = input("Enter status (To Start / In Progress / Completed): ").strip().title()
    if status not in ("To Start", "In Progress", "Completed"):
        print("Wrong status. Write To Start, In Progress or Completed.")
        return ""
    return status


def get_valid_rating():
    """Ask the user for a valid rating from 1 to 10."""
    try:
        rating = int(input("Enter rating from 1 to 10: ").strip())
    except ValueError:
        print("Wrong input. Enter a number only.")
        return 0

    if rating < 1 or rating > 10:
        print("Wrong rating. Enter a value between 1 and 10.")
        return 0

    return rating


def add_entry(watchlist):
    """Add a new movie or book to the watchlist and validate inputs."""
    title = input("Enter movie or book name: ").strip()
    if title == "" or "|" in title:
        print("Wrong name. Do not leave it empty or use the | symbol.")
        return

    old_title = find_title(watchlist, title)
    if old_title != "":
        print("This name is already saved:", old_title)
        return

    entry_type = input("Enter type (Movie or Book): ").strip().title()
    if entry_type not in ("Movie", "Book"):
        print("Wrong type. Please write Movie or Book.")
        return

    genre = input("Enter genre like Action, Comedy, Sci-Fi: ").strip().title()
    clean_genre = (
        genre.replace(" ", "")
        .replace("-", "")
        .replace(",", "")
        .replace("&", "")
        .replace("/", "")
    )

    if genre == "" or "|" in genre or not clean_genre.isalpha():
        print("Wrong genre. Use letters and common separators only; do not use |.")
        return

    status = get_valid_status()
    if status == "":
        return

    if status == "To Start":
        rating = 0
        print("Not started yet, so rating is 0.")
    else:
        rating = get_valid_rating()
        if rating == 0:
            return

    watchlist[title] = {
        "type": entry_type,
        "genre": genre,
        "status": status,
        "rating": rating
    }
    print("Saved successfully:", title)


def update_entry(watchlist):
    """Update the status, rating, or both for a saved movie or book."""
    if len(watchlist) == 0:
        print("Watchlist is empty. Nothing to update.")
        return

    s_name = input("Enter name to update: ").strip()
    found = find_title(watchlist, s_name)

    if found == "":
        print("Name not found in watchlist.")
        return

    print("Old status:", watchlist[found]["status"])
    print("Old rating:", watchlist[found]["rating"])
    print("1. Update status")
    print("2. Update rating")
    print("3. Update both")

    choice = input("Choose 1, 2 or 3: ").strip()

    if choice == "1":
        new_status = get_valid_status()
        if new_status == "":
            return

        old_status = watchlist[found]["status"]

        if new_status == "To Start":
            watchlist[found]["status"] = "To Start"
            watchlist[found]["rating"] = 0
            print("Status updated and rating set to 0.")

        elif old_status == "To Start":
            print("Now enter a rating because the status is changing from To Start.")
            new_rating = get_valid_rating()
            if new_rating == 0:
                return

            watchlist[found]["status"] = new_status
            watchlist[found]["rating"] = new_rating
            print("Status and rating updated.")

        else:
            watchlist[found]["status"] = new_status
            print("Status updated.")

    elif choice == "2":
        if watchlist[found]["status"] == "To Start":
            print("Status is To Start. Change the status first to give a rating.")
            return

        new_rating = get_valid_rating()
        if new_rating == 0:
            return

        watchlist[found]["rating"] = new_rating
        print("Rating updated.")

    elif choice == "3":
        new_status = get_valid_status()
        if new_status == "":
            return

        if new_status == "To Start":
            watchlist[found]["status"] = "To Start"
            watchlist[found]["rating"] = 0
            print("Status updated to To Start and rating set to 0.")
            return

        new_rating = get_valid_rating()
        if new_rating == 0:
            return

        watchlist[found]["status"] = new_status
        watchlist[found]["rating"] = new_rating
        print("Status and rating updated.")

    else:
        print("Wrong choice. Nothing changed.")


def delete_entry(watchlist):
    """Delete a saved movie or book from the watchlist."""
    if len(watchlist) == 0:
        print("Watchlist is empty. Nothing to delete.")
        return

    s_name = input("Enter name to delete: ").strip()
    found = find_title(watchlist, s_name)

    if found == "":
        print("Name not found in watchlist.")
    else:
        del watchlist[found]
        print("Deleted:", found)


def show_top_rated(watchlist):
    """Show rated movies and books in descending rating order."""
    if len(watchlist) == 0:
        print("Watchlist is empty. Nothing to show.")
        return

    r_list = []
    for title, details in watchlist.items():
        rating = details["rating"]
        if rating > 0:
            r_list.append((-rating, title.lower(), title))

    if len(r_list) == 0:
        print("No rated items available yet.")
        return

    r_list.sort()
    print("Top-rated list:")
    rank = 1

    for neg_rating, lower_title, title in r_list:
        real_rating = -neg_rating
        item_type = watchlist[title]["type"]
        print(
            str(rank) + ". " + title + " - " + item_type
            + " - rating: " + str(real_rating) + "/10"
        )
        rank = rank + 1
