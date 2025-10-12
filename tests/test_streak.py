import pytest
from streak import longest_positive_streak

def test_longest_positive_streak_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_longest_positive_streak_multiple_streaks():
    """Test that the function returns the longest of multiple streaks."""
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_longest_positive_streak_with_zeros():
    """Test that zeros break the streak."""
    assert longest_positive_streak([1, 2, 0, 3, 4]) == 2

def test_longest_positive_streak_with_negatives():
    """Test that negative numbers break the streak."""
    assert longest_positive_streak([1, 2, -3, 4, 5, 6]) == 3

def test_longest_positive_streak_no_positive_numbers():
    """Test that a list with no positive numbers returns a streak of 0."""
    assert longest_positive_streak([-1, -2, 0, -5]) == 0

def test_longest_positive_streak_all_positive():
    """Test that a list of all positive numbers returns the length of the list."""
    assert longest_positive_streak([1, 1, 1, 1, 1]) == 5
