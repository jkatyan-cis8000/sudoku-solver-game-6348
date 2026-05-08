"""Game logic module for Sudoku puzzle generation and difficulty levels."""

import random
from typing import List, Optional, Tuple

from sudoku_board import SudokuBoard


class SudokuGameLogic:
    """Handles Sudoku puzzle generation with configurable difficulty levels."""

    def __init__(self) -> None:
        """Initialize the game logic with default difficulty settings."""
        self._difficulty_settings = {
            'easy': 30,
            'medium': 40,
            'hard': 50,
        }

    def generate_puzzle(self, difficulty: str = 'medium') -> SudokuBoard:
        """Generate a new Sudoku puzzle with the specified difficulty.

        Args:
            difficulty: Difficulty level ('easy', 'medium', 'hard')

        Returns:
            A new SudokuBoard with a puzzle

        Raises:
            ValueError: If difficulty is not recognized
        """
        if difficulty not in self._difficulty_settings:
            raise ValueError(
                f"Invalid difficulty: {difficulty}. "
                f"Must be one of {list(self._difficulty_settings.keys())}"
            )

        # Generate a complete valid board
        full_board = self._generate_full_board()

        # Create a copy and remove digits based on difficulty
        puzzle = SudokuBoard()
        cells_to_remove = self._difficulty_settings[difficulty]

        # Create list of all positions
        positions = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(positions)

        # Remove the specified number of cells
        for i in range(cells_to_remove):
            row, col = positions[i]
            puzzle.set_cell(row, col, full_board.get_cell(row, col))

        # Fill remaining cells with empty values
        for r in range(9):
            for c in range(9):
                if puzzle.get_cell(r, c) is None:
                    puzzle.set_cell(r, c, 0)

        return puzzle

    def _generate_full_board(self) -> SudokuBoard:
        """Generate a complete valid Sudoku board using backtracking.

        Returns:
            A complete valid SudokuBoard
        """
        board = SudokuBoard()

        if self._solve_board(board):
            return board
        raise RuntimeError("Failed to generate a valid board")

    def _solve_board(self, board: SudokuBoard) -> bool:
        """Solve the board using backtracking algorithm.

        Args:
            board: The board to solve (modifies in place)

        Returns:
            True if solved, False otherwise
        """
        # Find empty cell
        for row in range(9):
            for col in range(9):
                if board.get_cell(row, col) in (None, 0):
                    # Try digits 1-9 in random order
                    digits = list(range(1, 10))
                    random.shuffle(digits)

                    for digit in digits:
                        if self._is_valid_placement(board, row, col, digit):
                            board.set_cell(row, col, digit)

                            if self._solve_board(board):
                                return True

                            board.set_cell(row, col, 0)

                    return False

        return True

    def _is_valid_placement(
        self,
        board: SudokuBoard,
        row: int,
        col: int,
        value: int,
    ) -> bool:
        """Check if placing a value at a cell is valid.

        Args:
            board: The board to check
            row: Row index
            col: Column index
            value: Value to place

        Returns:
            True if valid placement, False otherwise
        """
        # Check row
        for c in range(9):
            cell = board.get_cell(row, c)
            if cell == value:
                return False

        # Check column
        for r in range(9):
            cell = board.get_cell(r, col)
            if cell == value:
                return False

        # Check 3x3 subgrid
        start_row = (row // 3) * 3
        start_col = (col // 3) * 3
        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                cell = board.get_cell(r, c)
                if cell == value:
                    return False

        return True

    def get_hint(self, board: SudokuBoard) -> Optional[Tuple[int, int, int]]:
        """Get a hint for the current board state.

        Args:
            board: The current board state

        Returns:
            Tuple of (row, col, value) for a hint, or None if board is complete
        """
        for row in range(9):
            for col in range(9):
                if board.get_cell(row, col) in (None, 0):
                    # Find a valid value for this cell
                    for value in range(1, 10):
                        if self._is_valid_placement(board, row, col, value):
                            return (row, col, value)
        return None

    def verify_solution(self, board: SudokuBoard) -> bool:
        """Verify if the board represents a valid solution.

        Args:
            board: The board to verify

        Returns:
            True if the board is a valid solution, False otherwise
        """
        return board.is_complete()
