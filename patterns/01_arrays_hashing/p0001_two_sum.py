"""
1. Two Sum  (Easy)
Pattern: Arrays & Hashing
Link:    https://leetcode.com/problems/two-sum/

=== THINK BEFORE YOU CODE (fill this in) ===
1. Problem in my own words:
 
2. Which signal told me it's this pattern?

3. Brute force idea and its complexity:

4. Better idea:

5. Edge cases (empty, one element, duplicates, negatives...):

6. Final complexity:  Time O(?)   Space O(?)

Stuck? Open the hints in this folder's README.md one at a time.
Still stuck? Ask Claude:
  "LC 1: my idea is ___. I'm stuck at ___. Give me a hint, not the solution."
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
