"""Regression tests for the watchlist rating rules."""

import os
import tempfile
import unittest
from unittest.mock import patch

from modules import core_operations
import main


class RatingRuleTests(unittest.TestCase):
    def setUp(self):
        self.prompts = patch.object(core_operations, "prompt_or_cancel")
        self.prompt = self.prompts.start()
        self.output = patch.object(core_operations, "print")
        self.output.start()
        self.addCleanup(self.prompts.stop)
        self.addCleanup(self.output.stop)

    def set_prompt_answers(self, *answers):
        self.prompt.side_effect = list(answers)

    def test_add_in_progress_uses_zero_without_asking_for_rating(self):
        self.set_prompt_answers("Interstellar", "Movie", "Sci-Fi", "In Progress")
        watchlist = {}

        core_operations.add_entry(watchlist)

        self.assertEqual(watchlist["Interstellar"]["status"], "In Progress")
        self.assertEqual(watchlist["Interstellar"]["rating"], 0)
        self.assertEqual(self.prompt.call_count, 4)

    def test_add_to_start_uses_zero_without_asking_for_rating(self):
        self.set_prompt_answers("Atomic Habits", "Book", "Self-Help", "To Start")
        watchlist = {}

        core_operations.add_entry(watchlist)

        self.assertEqual(watchlist["Atomic Habits"]["rating"], 0)
        self.assertEqual(self.prompt.call_count, 4)

    def test_add_completed_accepts_rating_one_to_ten(self):
        self.set_prompt_answers("RRR", "Movie", "Action", "Completed", "9")
        watchlist = {}

        core_operations.add_entry(watchlist)

        self.assertEqual(watchlist["RRR"]["status"], "Completed")
        self.assertEqual(watchlist["RRR"]["rating"], 9)
        self.assertEqual(self.prompt.call_count, 5)

    def test_change_completed_to_in_progress_resets_rating(self):
        self.set_prompt_answers("RRR", "1", "In Progress")
        watchlist = {
            "RRR": {"type": "Movie", "genre": "Action", "status": "Completed", "rating": 9}
        }

        core_operations.update_entry(watchlist)

        self.assertEqual(watchlist["RRR"]["status"], "In Progress")
        self.assertEqual(watchlist["RRR"]["rating"], 0)
        self.assertEqual(self.prompt.call_count, 3)

    def test_change_in_progress_to_completed_requires_rating(self):
        self.set_prompt_answers("Interstellar", "1", "Completed", "8")
        watchlist = {
            "Interstellar": {"type": "Movie", "genre": "Sci-Fi", "status": "In Progress", "rating": 0}
        }

        core_operations.update_entry(watchlist)

        self.assertEqual(watchlist["Interstellar"]["status"], "Completed")
        self.assertEqual(watchlist["Interstellar"]["rating"], 8)
        self.assertEqual(self.prompt.call_count, 4)

    def test_rating_only_update_is_blocked_for_in_progress(self):
        self.set_prompt_answers("Interstellar", "2", None)
        watchlist = {
            "Interstellar": {"type": "Movie", "genre": "Sci-Fi", "status": "In Progress", "rating": 0}
        }

        core_operations.update_entry(watchlist)

        self.assertEqual(watchlist["Interstellar"]["status"], "In Progress")
        self.assertEqual(watchlist["Interstellar"]["rating"], 0)
        self.assertEqual(self.prompt.call_count, 3)

    def test_update_both_to_in_progress_sets_rating_zero(self):
        self.set_prompt_answers("RRR", "3", "In Progress")
        watchlist = {
            "RRR": {"type": "Movie", "genre": "Action", "status": "Completed", "rating": 9}
        }

        core_operations.update_entry(watchlist)

        self.assertEqual(watchlist["RRR"]["status"], "In Progress")
        self.assertEqual(watchlist["RRR"]["rating"], 0)
        self.assertEqual(self.prompt.call_count, 3)

    def test_load_migrates_legacy_in_progress_rating_to_zero(self):
        data = (
            "Interstellar|Movie|Sci-Fi|In Progress|8\n"
            "RRR|Movie|Action|Completed|9\n"
            "Atomic Habits|Book|Self-Help|To Start|0\n"
        )
        with tempfile.TemporaryDirectory() as directory:
            old_cwd = os.getcwd()
            try:
                os.chdir(directory)
                with open("watchlist.txt", "w", encoding="utf-8") as file:
                    file.write(data)
                with patch.object(main, "print"):
                    watchlist = main.load_watchlist()
            finally:
                os.chdir(old_cwd)

        self.assertEqual(watchlist["Interstellar"]["rating"], 0)
        self.assertEqual(watchlist["RRR"]["rating"], 9)
        self.assertEqual(watchlist["Atomic Habits"]["rating"], 0)


if __name__ == "__main__":
    unittest.main()
