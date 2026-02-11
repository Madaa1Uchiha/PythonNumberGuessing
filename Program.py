from NumberGen import NumberGenerator

class Program:

    @staticmethod
    def Att_Gues():
        guesses = 0
        attempts = 10
        return guesses, attempts

    @staticmethod
    def main():
        while True:  # outer loop for replay
            print("Welcome to the Number Guessing Game")
            print("Guess a number between 1 and 100")
            print("You have 10 attempts")

            ready = input("Type yes or y to start: ").lower()
            if ready not in ["yes", "y"]:
                print("Game cancelled")
                break

            numGen = NumberGenerator()
            number = numGen.number

            guesses, attempts = Program.Att_Gues()

            while guesses < attempts:
                try:
                    guess = int(input(f"Attempt {guesses + 1}: "))
                except ValueError:
                    print("Enter a valid number")
                    continue

                guesses += 1

                if guess == number:
                    print(f"Correct. You guessed in {guesses} attempts")
                    break
                elif guess < number:
                    print("Too low")
                else:
                    print("Too high")

            if guesses == attempts and guess != number:
                print(f"You ran out of attempts. The number was {number}")

            play_again = input("Play again? yes or y: ").lower()
            if play_again not in ["yes", "y"]:
                print("Thanks for playing")
                break

if __name__ == "__main__":
    Program.main()
