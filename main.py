"""Main module for Sudoku game integration and game loop."""

import sys
from typing import Optional

from game_logic import SudokuGameLogic
from sudoku_board import SudokuBoard
from ui import SudokuUI


class SudokuGame:
    """Main game class that integrates all components."""

    def __init__(self) -> None:
        """Initialize the Sudoku game with all components."""
        self._game_logic = SudokuGameLogic()
        self._board: Optional[SudokuBoard] = None
        self._difficulty = 'medium'
        self._ui = SudokuUI(SudokuBoard())

    def start_game(self) -> None:
        """Start the main game loop."""
        print("Welcome to Sudoku!")
        self._select_difficulty()
        self._new_game()
        self._game_loop()

    def _select_difficulty(self) -> None:
        """Allow user to select difficulty level."""
        print("\nSelect difficulty:")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")

        while True:
            choice = input("> ").strip().lower()
            if choice in ('1', 'easy'):
                self._difficulty = 'easy'
                break
            elif choice in ('2', 'medium'):
                self._difficulty = 'medium'
                break
            elif choice in ('3', 'hard'):
                self._difficulty = 'hard'
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")

    def _new_game(self) -> None:
        """Start a new game with a generated puzzle."""
        self._board = self._game_logic.generate_puzzle(self._difficulty)
        self._ui = SudokuUI(self._board)
        print(f"\nNew {self._difficulty} game started!")
        self._ui.display_board()

    def _game_loop(self) -> None:
        """Main game loop handling user input and game state."""
        while True:
            try:
                move = self._ui.get_user_input()

                if move is None:
                    print("Thanks for playing!")
                    break

                row, col, value = move

                if not self._board.is_valid_move(row, col, value):
                    self._ui.display_invalid_move(row, col, value)
                    continue

                self._board.set_cell(row, col, value)
                self._ui.display_board()

                if self._board.is_complete():
                    self._ui.display_victory()
                    break

            except KeyboardInterrupt:
                print("\nGame interrupted. Thanks for playing!")
                break
            except EOFError:
                print("\nThanks for playing!")
                break

    def play_again(self) -> bool:
        """Ask user if they want to play another game.

        Returns:
            True if user wants to play again, False otherwise
        """
        print("\nPlay again? (y/n)")
        choice = input("> ").strip().lower()
        return choice in ('y', 'yes')


def main() -> int:
    """Main entry point for the Sudoku game.

    Returns:
        Exit code (0 for success)
    """
    game = SudokuGame()

    while True:
        game.start_game()
        if not game.play_again():
            break

    return 0


if __name__ == '__main__':
    sys.exit(main())
