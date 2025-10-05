import pytest
from streak import longest_positive_streak

def test_empty():
    assert longest_positive_streak([]) == 0

def test_all_positive():
    assert longest_positive_streak([1, 1, 1]) == 3

def test_multiple_streaks():
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_with_zeros_negatives():
    assert longest_positive_streak([0, -1, 2, 3, 0, 4]) == 2

@pytest.mark.parametrize("nums,expected", [
    ([10], 1),
    ([1, -1, 1, -1, 1], 1),
    ([-1, 0, -2, 0], 0),
])
def test_parametrized(nums, expected):
    assert longest_positive_streak(nums) == expected
