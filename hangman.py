import random
import time
import threading

class HangmanGame:
    def __init__(self, phrases=None, lives=6, timer=15):
        if phrases is None:
            self.phrases = [
                "python", "open ai", "machine learning", "data science", "artificial intelligence"
            ]
        else:
            self.phrases = phrases
        self.lives = lives
        self.timer = timer
        self.answer = random.choice(self.phrases).lower()
        self.guessed_letters = set()
        self.display_word = self._create_display_word()
        self.time_up = False

    def _create_display_word(self):
        return "".join([letter if letter == " " else "_" for letter in self.answer])

    def guess_letter(self, letter):
        letter = letter.lower()
        if self.time_up:
            self.lives -= 1
            self.time_up = False
            return False

        if letter in self.answer:
            self.guessed_letters.add(letter)
            self.display_word = "".join([
                ch if ch in self.guessed_letters or ch == " " else "_"
                for ch in self.answer
            ])
            return True
        else:
            self.lives -= 1
            return False

    def is_won(self):
        return "_" not in self.display_word

    def is_lost(self):
        return self.lives <= 0

    def start_timer(self):
        def countdown():
            time.sleep(self.timer)
            self.time_up = True

        t = threading.Thread(target=countdown)
        t.daemon = True
        t.start()

    def play(self):
        print(f"Welcome to Hangman! You have {self.lives} lives and {self.timer} seconds per guess.")
        while not self.is_won() and not self.is_lost():
            print(f"\nLives: {self.lives}")
            print(f"Word: {self.display_word}")
            print("Enter a letter (or 'q' to quit): ")

            self.time_up = False
            self.start_timer()
            try:
                guess = input().strip()
                if self.time_up:
                    print("Time's up! Lost one life.")
                    continue
                if guess == 'q':
                    print(f"Quitting. The answer was: {self.answer}")
                    return
                if len(guess) != 1 or not guess.isalpha():
                    print("Please enter a single letter.")
                    continue
                if guess in self.guessed_letters:
                    print("You already guessed that letter.")
                    continue
                if self.guess_letter(guess):
                    print("Correct guess!")
                else:
                    print("Wrong guess!")
            except KeyboardInterrupt:
                print(f"\nGame interrupted. The answer was: {self.answer}")
                return

        if self.is_won():
            print(f"\nCongratulations! You won! The answer was: {self.answer}")
        elif self.is_lost():
            print(f"\nGame over! You lost. The answer was: {self.answer}")

if __name__ == "__main__":
    game = HangmanGame()
    game.play()