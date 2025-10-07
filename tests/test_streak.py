import pytest
from streak import longest_positive_streak

def test_empty_list_returns_zero():
    assert longest_positive_streak([]) == 0

def test_all_positive():
    assert longest_positive_streak([1, 1, 1]) == 3

def test_multiple_streaks_longest_wins():
    nums = [2, 3, -1, 5, 6, 7, 0, 4]
    assert longest_positive_streak(nums) == 3

@pytest.mark.parametrize(
    "nums, expected",
    [
        ([0, 0, 0], 0),
        ([-1, -2, -3], 0),
        ([0, 1, 2, 0, 3, 4, 5, -1, 6], 3),
        ([1, 2, 0, 1, 2, 3, 4], 4),
    ],
)
def test_zeros_and_negatives_break_streak(nums, expected):
    assert longest_positive_streak(nums) == expected

def test_single_element_cases():
    assert longest_positive_streak([0]) == 0
    assert longest_positive_streak([-5]) == 0
    assert longest_positive_streak([7]) == 1
