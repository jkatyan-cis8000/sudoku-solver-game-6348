"""UI module for interactive CLI Sudoku game."""

from typing import Optional, Tuple

from sudoku_board import SudokuBoard


class SudokuUI:
    """Interactive CLI UI for the Sudoku game."""

    def __init__(self, board: SudokuBoard) -> None:
        """Initialize the UI with a Sudoku board.

        Args:
            board: The SudokuBoard instance to display and interact with
        """
        self._board = board

    def display_board(self) -> None:
        """Display the current state of the Sudoku board."""
        print("\n+-------+-------+-------+")
        for i, row in enumerate(self._board._grid):
            if i > 0 and i % 3 == 0:
                print("+-------+-------+-------+")
            row_str = "| " + " | ".join(
                str(v) if v is not None else "." for v in row
            ) + " |"
            print(row_str)
        print("+-------+-------+-------+\n")

    def get_user_input(self) -> Optional[Tuple[int, int, int]]:
        """Prompt user for cell position and value.

        Returns:
            Tuple of (row, col, value) or None if user wants to quit
        """
        try:
            print("Enter your move (row col value) or 'q' to quit:")
            print("Rows and columns are 1-9, value is 1-9")
            user_input = input("> ").strip()

            if user_input.lower() == 'q':
                return None

            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Use: row col value (e.g., '3 5 7')")
                return self.get_user_input()

            row = int(parts[0]) - 1
            col = int(parts[1]) - 1
            value = int(parts[2])

            if not (0 <= row < 9 and 0 <= col < 9):
                print("Invalid position. Rows and columns must be 1-9.")
                return self.get_user_input()

            if not (1 <= value <= 9):
                print("Invalid value. Must be 1-9.")
                return self.get_user_input()

            return (row, col, value)

        except ValueError:
            print("Invalid input. Please enter numbers only.")
            return self.get_user_input()

    def display_message(self, message: str) -> None:
        """Display a message to the user.

        Args:
            message: The message to display
        """
        print(message)

    def display_error(self, error: str) -> None:
        """Display an error message to the user.

        Args:
            error: The error message to display
        """
        print(f"Error: {error}")

    def display_victory(self) -> None:
        """Display victory message."""
        print("\n🎉 Congratulations! You solved the puzzle!")

    def display_invalid_move(self, row: int, col: int, value: int) -> None:
        """Display message for invalid move.

        Args:
            row: Row index
            col: Column index
            value: The value that was invalid
        """
        print(f"Invalid move: {value} cannot be placed at ({row + 1}, {col + 1})")
