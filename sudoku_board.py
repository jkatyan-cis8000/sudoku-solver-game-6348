"""Sudoku Board module for managing 9x9 grid and validation."""

from typing import List, Optional, Tuple


class SudokuBoard:
    """Manages a 9x9 Sudoku grid with validation for rows, columns, and 3x3 subgrids."""

    def __init__(self) -> None:
        """Initialize an empty 9x9 Sudoku grid."""
        self._grid: List[List[Optional[int]]] = [[None for _ in range(9)] for _ in range(9)]

    def get_cell(self, row: int, col: int) -> Optional[int]:
        """Get the value at a specific cell.

        Args:
            row: Row index (0-8)
            col: Column index (0-8)

        Returns:
            The value at the cell, or None/0 if empty

        Raises:
            ValueError: If row or column is out of bounds
        """
        if not (0 <= row < 9 and 0 <= col < 9):
            raise ValueError(f"Invalid position: ({row}, {col})")
        return self._grid[row][col]

    def set_cell(self, row: int, col: int, value: Optional[int]) -> None:
        """Set the value at a specific cell.

        Args:
            row: Row index (0-8)
            col: Column index (0-8)
            value: The value to set (1-9) or None/0 for empty

        Raises:
            ValueError: If row, column is out of bounds or value is invalid
        """
        if not (0 <= row < 9 and 0 <= col < 9):
            raise ValueError(f"Invalid position: ({row}, {col})")
        if value is not None and not (1 <= value <= 9):
            raise ValueError(f"Invalid value: {value}. Must be 1-9 or None/0 for empty")
        self._grid[row][col] = value

    def validate_row(self, row: int) -> bool:
        """Validate that a row contains digits 1-9 at most once.

        Args:
            row: Row index (0-8)

        Returns:
            True if the row is valid (no duplicates of non-empty cells), False otherwise

        Raises:
            ValueError: If row is out of bounds
        """
        if not (0 <= row < 9):
            raise ValueError(f"Invalid row: {row}")
        seen = set()
        for col in range(9):
            value = self._grid[row][col]
            if value is not None:
                if value in seen:
                    return False
                seen.add(value)
        return True

    def validate_col(self, col: int) -> bool:
        """Validate that a column contains digits 1-9 at most once.

        Args:
            col: Column index (0-8)

        Returns:
            True if the column is valid (no duplicates of non-empty cells), False otherwise

        Raises:
            ValueError: If column is out of bounds
        """
        if not (0 <= col < 9):
            raise ValueError(f"Invalid column: {col}")
        seen = set()
        for row in range(9):
            value = self._grid[row][col]
            if value is not None:
                if value in seen:
                    return False
                seen.add(value)
        return True

    def validate_subgrid(self, row: int, col: int) -> bool:
        """Validate that a 3x3 subgrid contains digits 1-9 at most once.

        Args:
            row: Row index (0-8) - any cell in the subgrid
            col: Column index (0-8) - any cell in the subgrid

        Returns:
            True if the subgrid is valid (no duplicates of non-empty cells), False otherwise

        Raises:
            ValueError: If row or column is out of bounds
        """
        if not (0 <= row < 9 and 0 <= col < 9):
            raise ValueError(f"Invalid position: ({row}, {col})")
        start_row = (row // 3) * 3
        start_col = (col // 3) * 3
        seen = set()
        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                value = self._grid[r][c]
                if value is not None:
                    if value in seen:
                        return False
                    seen.add(value)
        return True

    def is_valid_move(self, row: int, col: int, value: int) -> bool:
        """Check if placing a value at a cell is valid according to Sudoku rules.

        Args:
            row: Row index (0-8)
            col: Column index (0-8)
            value: The value to check (1-9)

        Returns:
            True if the move is valid, False otherwise

        Raises:
            ValueError: If row, column is out of bounds or value is invalid
        """
        if not (0 <= row < 9 and 0 <= col < 9):
            raise ValueError(f"Invalid position: ({row}, {col})")
        if not (1 <= value <= 9):
            raise ValueError(f"Invalid value: {value}. Must be 1-9")
        if self._grid[row][col] is not None:
            return False
        original = self._grid[row][col]
        self._grid[row][col] = value
        is_valid = (
            self.validate_row(row)
            and self.validate_col(col)
            and self.validate_subgrid(row, col)
        )
        self._grid[row][col] = original
        return is_valid

    def is_complete(self) -> bool:
        """Check if the puzzle is completely solved.

        Returns:
            True if the board is full and valid, False otherwise
        """
        for row in range(9):
            if not self.validate_row(row):
                return False
        for col in range(9):
            if not self.validate_col(col):
                return False
        for row in range(0, 9, 3):
            for col in range(0, 9, 3):
                if not self.validate_subgrid(row, col):
                    return False
        for row in range(9):
            for col in range(9):
                if self._grid[row][col] is None:
                    return False
        return True

    def __str__(self) -> str:
        """Return a string representation of the board."""
        lines = []
        for i, row in enumerate(self._grid):
            if i > 0 and i % 3 == 0:
                lines.append("+-------+-------+-------+")
            row_str = "| " + " | ".join(str(v) if v is not None else "." for v in row) + " |"
            lines.append(row_str)
        lines.append("+-------+-------+-------+")
        return "\n".join(lines)

    def __repr__(self) -> str:
        """Return a detailed string representation of the board."""
        return f"SudokuBoard(grid={self._grid})"
