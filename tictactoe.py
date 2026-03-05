import random
from enum import Enum


class Symbol(Enum):
    X = "X"
    O = "O"


class TicTacToe:
    def __init__(self, size: int):
        self.size: int = size
        self.grid: list[list[str]] = []

    # Main Game
    def start_game(self) -> None:
        while True:
            running: bool = True
            bot_turn: bool = random.choice([True, False])
            self.grid: list[list[str]] = self._setup_grid()

            # Let player choose X or O
            while True:
                try:
                    player = Symbol(input("Choose X or O: ").upper())
                    break
                except ValueError:
                    print("Invalid choice. Please enter X or O.")

            # Bot is the opposite of the player
            bot: Symbol = Symbol.O if player == Symbol.X else Symbol.X

            # Game loop
            while (running):
                # Bot's turn
                if (bot_turn):
                    print("Bot is playing")
                    while (True):
                        column: int = self._get_random_number()
                        row: int = self._get_random_number()

                        # Verify if the cell is empty
                        if self.grid[row][column] == " ":
                            self.grid[row][column] = bot.value
                            break

                else:
                    # Player's turn
                    while (True):
                        print("Choose column : ")
                        column: int = self._get_position()
                        print("Choose row : ")
                        row: int = self._get_position()

                        # Verify if the cell is empty
                        if self.grid[row][column] == " ":
                            self.grid[row][column] = player.value
                            break
                        else:
                            print(
                                "This cell is already occupied, choose another one.")

                self._print_grid()

                # Verify if the game is over (win or draw)
                current_player: str = player if not bot_turn else bot
                if (
                    self._check_vertical_win(column=column, current_player=current_player) or
                    self._check_horizontal_win(row=row, current_player=current_player) or
                    self._check_diagonal_win(row=row, column=column, current_player=current_player) or
                    self._is_board_full()
                ):
                    # Ask if the player wants to play again
                    while True:
                        print("Play again y/n?")
                        choice = input().lower()
                        if choice == "n":
                            print("Thank you for playing")
                            return

                        elif choice == "y":
                            running = False
                            break

                        else:
                            print("Invalid input, please enter y or n.")

                # Switch who plays next
                bot_turn = not bot_turn

    def _get_random_number(self) -> int:
        return random.randint(0, self.size-1)

    def _check_vertical_win(self, column: int, current_player: str) -> bool:
        # Check if the Y axis is full with the current player's symbol if so the current player wins
        for i in range(0, self.size):
            if (self.grid[i][column] != current_player.value):
                return False

        print(f"Congrats {current_player.value} you won")
        return True

    def _check_horizontal_win(self, row: int, current_player: str) -> bool:
        # Check if the X axis is full with the current player's symbol if so the current player wins
        for i in range(0, self.size):
            if (self.grid[row][i] != current_player.value):
                return False

        print(f"Congrats {current_player.value} you won")
        return True

    def _check_diagonal_win(self, row: int, column: int, current_player: str) -> bool:
        # Check if the FIRST diagonal is full with the current player's symbol if so the current player wins
        if row == column:
            if all(self.grid[i][i] == current_player.value for i in range(self.size)):
                print(f"Congrats {current_player.value} you won")
                return True

        # Check if the SECOND diagonal is full with the current player's symbol if so the current player wins
        if row + column == self.size - 1:
            if all(self.grid[i][self.size - 1 - i] == current_player.value for i in range(self.size)):
                print(f"Congrats {current_player.value} you won")
                return True

        return False

    def _is_board_full(self) -> bool:
        # Check if the board is full if so it's a draw
        for row in self.grid:
            for cell in row:
                if cell == " ":
                    return False
        print("It's a draw!")
        return True

    def _get_position(self) -> int:
        # Retrieves the user's input as a position with validation
        while True:
            value = input().strip()
            if value == "":
                print("Input cannot be empty.")
                continue
            if not value.isdigit():
                print(
                    f"Invalid input, enter a number between 0 and {self.size - 1}")
                continue
            value = int(value)
            if 0 <= value < self.size:
                return value
            print(
                f"Invalid input, enter a number between 0 and {self.size - 1}")

    def _setup_grid(self) -> list[list[str]]:
        return [[" " for _ in range(self.size)] for _ in range(self.size)]

    def _print_grid(self) -> None:
        # Column
        print("   " + "   ".join([str(i) for i in range(self.size)]))
        # Rows
        for i, row in enumerate(self.grid):
            print(f"{i}  " + " | ".join(row))
            if i < self.size - 1:
                print("   " + "---" * (self.size - 1) + "---")
