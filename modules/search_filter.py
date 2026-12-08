from modules.voice_assistant import voice_print as print


def search_by_title(watchlist, title):
    """Search for a title case-insensitively and display its details."""
    query = title.strip().lower()
    found_items = []

    for item, details in watchlist.items():
        # The title is the dictionary key in our agreed data structure.
        if item.strip().lower() == query:
            found_items.append(item)
            print("Record found:")
            print("Title:", item)
            print("Type:", details["type"])
            print("Genre:", details["genre"])
            print("Status:", details["status"])
            print("Rating:", details["rating"])

    if not found_items:
        print(f"No record found with the title '{title}'.")

    return found_items


def filter_by_genre(watchlist, genre):
    """Display and return all records matching the requested genre."""
    query = genre.strip().lower()
    matches = []

    for title, details in watchlist.items():
        if details["genre"].strip().lower() == query:
            matches.append(title)

    if not matches:
        print(f"No movies or books found in the '{genre}' genre.")
        return matches

    print(f"Records found in the '{genre}' genre:")
    for title in matches:
        details = watchlist[title]
        print("Title:", title)
        print("Type:", details["type"])
        print("Genre:", details["genre"])
        print("Status:", details["status"])
        print("Rating:", details["rating"])
        print()

    return matches


def filter_by_type(watchlist, entry_type):
    """Display and return all records matching Movie or Book."""
    query = entry_type.strip().lower()

    if query not in ("movie", "book"):
        print("Please enter a valid type: Movie or Book.")
        return []

    matches = []

    for title, details in watchlist.items():
        if details["type"].strip().lower() == query:
            matches.append(title)

    if not matches:
        print(f"No records found for the type '{entry_type}'.")
        return matches

    print(f"Records of type '{entry_type.strip().title()}':")
    for title in matches:
        details = watchlist[title]
        print("Title:", title)
        print("Type:", details["type"])
        print("Genre:", details["genre"])
        print("Status:", details["status"])
        print("Rating:", details["rating"])
        print()

    return matches


def get_unique_genres(watchlist):
    """Return a set of unique genres, ignoring case and extra spaces."""
    unique_genres = set()

    for details in watchlist.values():
        genre = details["genre"].strip().lower()
        if genre:
            unique_genres.add(genre)

    if not unique_genres:
        print("No genres are available in the watchlist.")

    return unique_genres
