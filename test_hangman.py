import unittest
from hangman import HangmanGame

class TestHangman(unittest.TestCase):
    def setUp(self):
        self.game = HangmanGame(phrases=["python"], lives=3)

    def test_initial_state(self):
        self.assertEqual(self.game.display_word, "______")
        self.assertEqual(self.game.lives, 3)

    def test_correct_guess(self):
        result = self.game.guess_letter("p")
        self.assertTrue(result)
        self.assertIn("p", self.game.display_word)

    def test_incorrect_guess(self):
        result = self.game.guess_letter("z")
        self.assertFalse(result)
        self.assertEqual(self.game.lives, 2)

    def test_win_condition(self):
        for letter in "python":
            self.game.guess_letter(letter)
        self.assertTrue(self.game.is_won())
        self.assertFalse(self.game.is_lost())

    def test_loss_condition(self):
        self.game.guess_letter("a")
        self.game.guess_letter("b")
        self.game.guess_letter("c")
        self.assertTrue(self.game.is_lost())

if __name__ == "__main__":
    unittest.main()