# Movie & Book Watchlist Manager

A command-line application for organising a personal collection of movies and books. It supports adding and managing records, searching and filtering the collection, viewing ratings and statistics, and saving data locally between sessions. Optional offline text-to-speech assistance is available through `pyttsx3`.

## Features

- **Add records:** Add a movie or book with a title, type, genre, status, and rating.
- **View the collection:** Display all saved records and their details.
- **Search by title:** Find a record using a case-insensitive title search.
- **Filter by genre:** View records matching a selected genre.
- **Filter by type:** Display movies or books separately.
- **Update records:** Change a record's status, rating, or both.
- **Delete records:** Remove a record from the collection.
- **Top-rated records:** Display rated items in descending rating order.
- **Collection statistics:** View totals for entries, movies, books, statuses, and unique genres.
- **Local data persistence:** Load records when the application starts and save changes to `watchlist.txt`.
- **Retryable input validation:** Invalid entries are re-prompted at the same step instead of abandoning the current operation.
- **Operation cancellation:** Type `cancel` at an operation prompt to return safely to the main menu.
- **Optional voice assistance:** Use offline text-to-speech for menu options, prompts, messages, and record information.
- **Multiple voice modes:** Choose between Full Voice Mode and Quick Voice Mode.

## Technology Stack

- **Python 3** — application logic and command-line interface.
- **pyttsx3 2.91** — optional offline text-to-speech.
- **Windows SAPI5** — speech engine used by `pyttsx3` on Windows.
- **Text file storage** — records are stored locally in `watchlist.txt`.
- **Python standard library** — file handling, input validation, sorting, and collection processing.

The application does not require a database or an external web API. Speech synthesis runs locally after the dependency has been installed.

## Project Structure

```text
movie-book-watchlist-manager/
|
|-- main.py
|-- requirements.txt
|-- watchlist.txt
|
|-- modules/
|   |-- __init__.py
|   |-- core_operations.py
|   |-- input_helpers.py
|   |-- menu.py
|   |-- search_filter.py
|   |-- statistics.py
|   |-- voice_assistant.py
|
|-- documentation/
|-- CONTRIBUTING.md
|-- LICENSE
|-- README.md
```

### Module Responsibilities

- **`main.py`** — application entry point; loads and saves the watchlist and connects the menu to the application functions.
- **`modules/core_operations.py`** — adds, updates, and deletes records, and displays top-rated items.
- **`modules/input_helpers.py`** — provides a shared input prompt that supports cancellation and voice-aware output.
- **`modules/search_filter.py`** — searches by title, filters by genre or type, and returns the collection's unique genres.
- **`modules/statistics.py`** — displays all records and calculates collection statistics.
- **`modules/menu.py`** — displays the ten menu options and validates the user's selection.
- **`modules/voice_assistant.py`** — provides optional text-to-speech and voice-aware console input/output.
- **`requirements.txt`** — lists the external Python dependency.
- **`watchlist.txt`** — stores the saved movie and book records.

## Requirements

- Python 3 installed and available from the command line.
- Windows is recommended for the configured SAPI5 speech engine.
- An internet connection is required to install the Python dependency.

Internet access is not required for the application's local data operations or for speech synthesis after installation.

The current dependency is pinned in `requirements.txt`:

```text
pyttsx3==2.91
```

The project was tested locally with Python 3.14.6 and `pyttsx3` 2.91 on Windows.

## Installation

1. Clone or download the repository.
2. Open Command Prompt or a terminal in the project root directory (the directory containing `main.py`).
3. Install the required dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python main.py
   ```

No additional setup is required for normal text-only operation once the project dependencies are installed. If the speech engine cannot be initialised, the application continues in text-only mode.

## Usage

When the application starts, it asks whether voice assistance should be enabled:

```text
Enable voice assistance? (yes/no):
```

- Enter **`yes`** to enable spoken menus, prompts, messages, and record information.
- Enter **`no`** to use the regular text-based interface.

### Voice Assistance Modes

When voice assistance is enabled, users can choose between two menu announcement modes:

- **Full Voice Mode:** Speaks all ten menu options every time the menu is displayed.
- **Quick Voice Mode:** Speaks the ten menu options the first time only. Subsequent menu displays are not repeated, while input prompts, operation results, and important messages continue to be spoken.

Users can select the mode that best suits their preferences. Voice assistance can also be disabled to use the application in text-only mode.

### Main Menu Options

The application provides the following ten options:

1. Add Movie or Book
2. View All Records
3. Search by Title
4. Filter by Genre
5. Filter by Type
6. Update Record
7. Delete Record
8. View Top-Rated Records
9. View Collection Statistics
10. Exit

Follow the prompts shown by the application to complete an operation. The menu reappears after each operation. Select **10. Exit** or type **`exit`** at the main menu to save the current collection and close the application.

### Input Validation and Cancellation

- If an entry is invalid, the application displays an error message and asks for that same field again.
- At any prompt within an operation, type **`cancel`** to abandon the current operation and return to the main menu.
- Cancelling an Add operation does not create an incomplete record.
- Update changes are applied only after all required values have been entered successfully. Cancelling midway leaves the original record unchanged.
- Cancelling a Delete operation does not remove a record.
- At the main menu, type **`exit`** or **`quit`** as a shortcut for option 10.

Error messages, retry prompts, and cancellation confirmations use the selected voice output mode when voice assistance is enabled.

## Watchlist Data Format

Records are stored in `watchlist.txt`, with one record per line and a vertical bar (`|`) separating the fields:

```text
Title|Type|Genre|Status|Rating
```

Example:

```text
The Matrix|Movie|Sci-Fi|Completed|9
Atomic Habits|Book|Self-Help|To Start|0
```

The application uses the following values and validation rules:

- **Type:** `Movie` or `Book`.
- **Status:** `To Start`, `In Progress`, or `Completed`.
- **Rating:** `0` for an item with status `To Start`; otherwise an integer from `1` to `10`.
- **Title:** Titles are checked for duplicates without considering letter case.
- **Separator:** The `|` character is reserved as the data-file separator and is not accepted in titles or genres.

The title is used as the key in the in-memory watchlist dictionary. Each record stores its type, genre, status, and rating.

The application loads records from `watchlist.txt` at startup. It saves successful additions, updates, and deletions, and saves again when the user exits. Invalid or duplicate lines found while loading are skipped with a message rather than being added to the collection.

## Voice Assistance and Accessibility

Voice assistance is optional. When enabled, `pyttsx3` speaks the application's console output and input prompts. On Windows, the voice assistant is configured to use the SAPI5 speech engine.

Voice synthesis is performed locally and does not send the watchlist contents to an online speech service.

The Full Voice Mode and Quick Voice Mode preferences allow users to control how frequently the menu options are announced. Retry prompts, error messages, and cancellation confirmations are also spoken when voice assistance is enabled.

The application remains usable without voice assistance. If NVDA or another screen reader is already reading the terminal, enabling application speech may result in overlapping announcements. Choose text-only mode if you prefer to rely on the screen reader alone.

## License

This project is distributed under the MIT License. See the [`LICENSE`](LICENSE) file for details.
