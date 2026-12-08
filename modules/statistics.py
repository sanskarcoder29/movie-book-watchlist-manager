from modules.voice_assistant import voice_print as print


def display_all_entries(watchlist):
    if not watchlist:
        print("Your watchlist is currently empty.")
        return

    print("\n--- MOVIE AND BOOK COLLECTION ---")

    count = 1
    for title, details in watchlist.items():
        print(f"\nRecord {count}:")
        print(f"Title: {title}")
        print(f"Type: {details['type']}")
        print(f"Genre: {details['genre']}")
        print(f"Status: {details['status']}")
        print(f"Rating: {details['rating']}/10")
        count = count + 1


def show_statistics(watchlist):
    print("\n--- COLLECTION STATISTICS ---")

    total_entries = len(watchlist)
    total_movies = 0
    total_books = 0
    completed = 0
    in_progress = 0
    to_start = 0
    genres = set()

    for details in watchlist.values():
        if details['type'] == "Movie":
            total_movies = total_movies + 1
        elif details['type'] == "Book":
            total_books = total_books + 1

        if details['status'] == "Completed":
            completed = completed + 1
        elif details['status'] == "In Progress":
            in_progress = in_progress + 1
        elif details['status'] == "To Start":
            to_start = to_start + 1

        genres.add(details['genre'].strip().lower())

    print(f"Total Entries: {total_entries}")
    print(f"Total Movies: {total_movies}")
    print(f"Total Books: {total_books}")
    print(f"Completed Entries: {completed}")
    print(f"In Progress Entries: {in_progress}")
    print(f"To Start Entries: {to_start}")
    print(f"Total Unique Genres: {len(genres)}")
