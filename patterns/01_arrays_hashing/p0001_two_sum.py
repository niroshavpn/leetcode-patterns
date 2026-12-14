"""
1. Two Sum  (Easy)
Pattern: Arrays & Hashing
Link:    https://leetcode.com/problems/two-sum/

"""

from typing import List, Optional  # noqa: F401

def two_sum(numbers: List[int], target: int) -> Optional[List[int]]:
    Result = {}
    for i, num in enumerate(numbers):
        need = target - num
        if need in Result:
            return [Result[need], i]
        Result[num] = i
    return None

if __name__ == "__main__":
    # Try the examples from the problem page here.
    pass
