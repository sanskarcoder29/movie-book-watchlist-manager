"""Shared input helpers for retryable and cancellable user prompts."""

from modules.voice_assistant import voice_input as input, voice_print as print


def prompt_or_cancel(prompt):
    """Read input, returning None when the user types 'cancel'.

    The caller is responsible for validating the returned value and repeating
    the same prompt when the value is invalid.
    """
    value = input(f"{prompt} (or type 'cancel' to return to the main menu): ").strip()

    if value.lower() == "cancel":
        print("Operation cancelled. Returning to the main menu.")
        return None

    return value
