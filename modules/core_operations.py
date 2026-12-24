"""Create, update, delete, and rank watchlist records."""

from modules.voice_assistant import voice_print as print
from modules.input_helpers import prompt_or_cancel


VALID_STATUSES = ("To Start", "In Progress", "Completed")


def find_title(watchlist, name):
    """Find a saved title ignoring extra spaces and letter case."""
    for old_title in watchlist:
        if old_title.strip().lower() == name.strip().lower():
            return old_title
    return ""


def get_valid_status():
    """Keep asking until a valid status is entered or the operation is cancelled."""
    while True:
        status = prompt_or_cancel(
            "Enter status (To Start / In Progress / Completed)"
        )
        if status is None:
            return None

        status = status.title()
        if status in VALID_STATUSES:
            return status

        print("Wrong status. Write To Start, In Progress or Completed.")


def get_valid_rating():
    """Keep asking until an integer rating from 1 to 10 is entered or cancelled."""
    while True:
        rating_text = prompt_or_cancel("Enter rating from 1 to 10")
        if rating_text is None:
            return None

        try:
            rating = int(rating_text)
        except ValueError:
            print("Wrong input. Enter a whole number from 1 to 10.")
            continue

        if 1 <= rating <= 10:
            return rating

        print("Wrong rating. Enter a value between 1 and 10.")


def add_entry(watchlist):
    """Add a record, retrying invalid fields and allowing cancellation."""
    while True:
        title = prompt_or_cancel("Enter movie or book name")
        if title is None:
            return
        if title == "" or "|" in title:
            print("Wrong name. Do not leave it empty or use the | symbol.")
            continue

        old_title = find_title(watchlist, title)
        if old_title:
            print("This name is already saved:", old_title)
            continue
        break

    while True:
        entry_type = prompt_or_cancel("Enter type (Movie or Book)")
        if entry_type is None:
            return
        entry_type = entry_type.title()
        if entry_type in ("Movie", "Book"):
            break
        print("Wrong type. Please write Movie or Book.")

    while True:
        genre = prompt_or_cancel("Enter genre like Action, Comedy, Sci-Fi")
        if genre is None:
            return
        genre = genre.title()
        clean_genre = (
            genre.replace(" ", "")
            .replace("-", "")
            .replace(",", "")
            .replace("&", "")
            .replace("/", "")
        )
        if genre != "" and "|" not in genre and clean_genre.isalpha():
            break
        print("Wrong genre. Use letters and common separators only; do not use |.")

    status = get_valid_status()
    if status is None:
        return

    if status in ("To Start", "In Progress"):
        rating = 0
        print("This item is not completed yet, so its rating is set to 0.")
    else:
        rating = get_valid_rating()
        if rating is None:
            return

    watchlist[title] = {
        "type": entry_type,
        "genre": genre,
        "status": status,
        "rating": rating,
    }
    print("Saved successfully:", title)


def update_entry(watchlist):
    """Update a record using retryable prompts and safe cancellation."""
    if not watchlist:
        print("Watchlist is empty. Nothing to update.")
        return

    while True:
        name = prompt_or_cancel("Enter name to update")
        if name is None:
            return
        found = find_title(watchlist, name)
        if found:
            break
        print("Name not found in watchlist. Please try again.")

    old_status = watchlist[found]["status"]
    old_rating = watchlist[found]["rating"]

    while True:
        print("Old status:", old_status)
        print("Old rating:", old_rating)
        print("1. Update status")
        print("2. Update rating")
        print("3. Update both")

        choice = prompt_or_cancel("Choose 1, 2 or 3")
        if choice is None:
            return
        if choice not in ("1", "2", "3"):
            print("Wrong choice. Enter 1, 2 or 3, or type cancel.")
            continue

        if choice == "2" and old_status != "Completed":
            print("Only Completed items can have a rating. Change the status to Completed first.")
            continue
        break

    # Gather all required values before changing the dictionary. If the user
    # cancels part-way through, the original record remains unchanged.
    if choice == "1":
        new_status = get_valid_status()
        if new_status is None:
            return

        if new_status in ("To Start", "In Progress"):
            new_rating = 0
        elif old_status != "Completed":
            print("Now enter a rating because the item is being marked as Completed.")
            new_rating = get_valid_rating()
            if new_rating is None:
                return
        else:
            new_rating = old_rating

        watchlist[found]["status"] = new_status
        watchlist[found]["rating"] = new_rating
        if new_status in ("To Start", "In Progress"):
            print("Status updated and rating set to 0.")
        elif old_status != "Completed":
            print("Status and rating updated.")
        else:
            print("Status updated.")

    elif choice == "2":
        new_rating = get_valid_rating()
        if new_rating is None:
            return
        watchlist[found]["rating"] = new_rating
        print("Rating updated.")

    else:
        new_status = get_valid_status()
        if new_status is None:
            return

        if new_status in ("To Start", "In Progress"):
            new_rating = 0
        else:
            new_rating = get_valid_rating()
            if new_rating is None:
                return

        watchlist[found]["status"] = new_status
        watchlist[found]["rating"] = new_rating
        if new_status in ("To Start", "In Progress"):
            print("Status updated and rating set to 0.")
        else:
            print("Status and rating updated.")


def delete_entry(watchlist):
    """Delete a record; retry unknown titles and allow cancellation."""
    if not watchlist:
        print("Watchlist is empty. Nothing to delete.")
        return

    while True:
        name = prompt_or_cancel("Enter name to delete")
        if name is None:
            return
        found = find_title(watchlist, name)
        if found:
            del watchlist[found]
            print("Deleted:", found)
            return
        print("Name not found in watchlist. Please try again.")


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
