from typing import List

def longest_positive_streak(nums: List[int]) -> int:
    """Return the length of the longest run of consecutive values strictly greater than 0."""
    max_streak = 0
    current = 0
    for x in nums:
        if x > 0:
            current += 1
            if current > max_streak:
                max_streak = current
        else:
            current = 0
    return max_streak
