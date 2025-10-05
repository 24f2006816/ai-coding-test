from typing import List

def longest_positive_streak(nums: List[int]) -> int:
    """Return the length of the longest run of consecutive values strictly greater than 0."""
    if not nums:
        return 0

    max_streak = 0
    cur = 0
    for x in nums:
        if x > 0:
            cur += 1
            max_streak = max(max_streak, cur)
        else:
            cur = 0
    return max_streak
