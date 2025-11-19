from random import randint


class NumberGuessGame:
    def __init__(self) -> None:
        self.min_range = 1
        self.max_range = 100
        self.number_to_guess = 0
        self.user_name = None

    def start(self) -> None:
        try:
            print("Welcome to the Number Guessing Game!")
            user_input_name = input("Please enter your name: ").strip()

            self.user_name = user_input_name

            print(f"Hello, {self.user_name}!")
            print("Are you are ready to start the game?")

            if self.validate_input():
                print("Cool, let's start")
                self.set_random_number()
                self.guess_number()
            else:
                print("Come back when you will be ready")

        except KeyboardInterrupt:
            print("\nSuccessfully exited the game!")

    def set_random_number(self):
        number = randint(self.min_range, self.max_range)

        self.number_to_guess = number

        print(f"Guess the number beetween {self.min_range} and {self.max_range}")

    def guess_number(self):
        while True:
            try:
                user_number_input = int(input("Guess the number: "))
            except ValueError:
                print("Invalid input! Please enter a whole number.")
                continue

            if not (self.min_range <= user_number_input <= self.max_range):
                print(
                    f"Your guess must be between {self.min_range} and {self.max_range}."
                )
                continue
            if user_number_input == self.number_to_guess:
                print(f"Correct! The number was {self.number_to_guess}")
                break
            else:
                if user_number_input > self.number_to_guess:
                    print(f"The number {user_number_input} is too big. Try again!")
                else:
                    print(f"The number {user_number_input} is too small. Try again!")

    def validate_input(self):
        valid_yes = ("y", "yes")
        valid_no = ("n", "no")

        while True:
            user_input = input("Type 'Y' (Yes) or 'N' (No): ").lower().strip()
            if user_input in valid_yes:
                return True
            elif user_input in valid_no:
                return False
            else:
                print("Invalid input. Please type 'Y' (Yes) or 'N' (No).")


game = NumberGuessGame()

game.start()
