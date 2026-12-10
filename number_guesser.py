import random


class NumberGuesser:
    def __init__(self, min_val: int = 1, max_val: int = 100, max_hints: int = 3):
        if min_val >= max_val:
            raise ValueError("min_val must be less than max_val.")
        self._min_val = min_val
        self._max_val = max_val
        self._max_hints = max_hints
        self._hints_used = 0

        self._secret_number = self.__generate_secret_number()
        self._parity = self.__compute_parity()
        self._factors = self.__compute_factors()
        self._multiples = self.__compute_multiples()
        self._larger = self.__compute_larger()
        self._smaller = self.__compute_smaller()

    def __generate_secret_number(self) -> int:
        return random.randint(self._min_val, self._max_val)

    def __compute_parity(self) -> str:
        return "even" if self._secret_number % 2 == 0 else "odd"

    def __compute_factors(self) -> list[int]:
        n = self._secret_number
        return [i for i in range(1, n + 1) if n % i == 0]

    def __compute_multiples(self) -> list[int]:
        n = self._secret_number
        if n == 0:
            return [0]
        return [m for m in range(n * 2, self._max_val + 1, n)]

    def __compute_larger(self) -> bool:
        midpoint = (self._min_val + self._max_val) / 2
        return self._secret_number > midpoint

    def __compute_smaller(self) -> bool:
        midpoint = (self._min_val + self._max_val) / 2
        return self._secret_number < midpoint

    @property
    def secret_number(self) -> int:
        return self._secret_number

    @property
    def parity(self) -> str:
        return self._parity

    @property
    def factors(self) -> list[int]:
        return list(self._factors)

    @property
    def multiples(self) -> list[int]:
        return list(self._multiples)

    @property
    def larger(self) -> bool:
        return self._larger

    @property
    def smaller(self) -> bool:
        return self._smaller

    @property
    def hints_remaining(self) -> int:
        return self._max_hints - self._hints_used

    def get_hint(self, hint_type: str) -> str:
        if self._hints_used >= self._max_hints:
            return "You have used all 3 hints!"

        key = hint_type.strip().lower()
        midpoint = (self._min_val + self._max_val) / 2

        if key == "parity":
            message = f"The number is {self.parity}."
        elif key == "factors":
            proper_factors = [f for f in self.factors if f != self.secret_number]
            if proper_factors:
                message = f"Factors (excluding itself): {proper_factors}"
            else:
                message = f"The only proper factor is {self.factors[0]} (it's prime or 1)."
        elif key == "multiples":
            if self.multiples:
                message = f"Multiples within {self._min_val}-{self._max_val}: {self.multiples[:5]}"
            else:
                message = f"No larger multiples of the number exist within {self._max_val}."
        elif key == "larger":
            if self.larger:
                message = f"Yes, the number is larger than {midpoint:g}."
            else:
                message = f"No, the number is not larger than {midpoint:g}."
        elif key == "smaller":
            if self.smaller:
                message = f"Yes, the number is smaller than {midpoint:g}."
            else:
                message = f"No, the number is not smaller than {midpoint:g}."
        else:
            return (
                "Unknown hint type. Choose from: "
                "parity, factors, multiples, larger, smaller."
            )

        self._hints_used += 1
        return f"{message} ({self.hints_remaining} hints left)"

    def check_guess(self, guess: int) -> str:
        if guess < self._secret_number:
            return "Too low! Try a higher number."
        if guess > self._secret_number:
            return "Too high! Try a lower number."
        return f"Spot on! The number was {self._secret_number}."


def run_chatbot_demo() -> None:
    bot = NumberGuesser(1, 100, max_hints=3)
    print(f"Chatbot: I'm thinking of a number between {bot._min_val} and {bot._max_val}.")
    print("Chatbot: Type a guess, 'hint <type>' (parity, factors, multiples, larger, smaller), or 'quit'.")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit"}:
            print(f"Chatbot: Game over! My number was {bot.secret_number}.")
            break
        if user_input.lower().startswith("hint"):
            parts = user_input.split(maxsplit=1)
            hint_key = parts[1] if len(parts) > 1 else ""
            print("Chatbot:", bot.get_hint(hint_key))
            continue

        try:
            guess = int(user_input)
        except ValueError:
            print("Chatbot: Please enter a whole number or ask for a hint.")
            continue

        result = bot.check_guess(guess)
        print("Chatbot:", result)
        if guess == bot.secret_number:
            break


if __name__ == "__main__":
    run_chatbot_demo()
