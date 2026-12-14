# 2. Two Pointers

## What is this pattern?
Use two indices that move toward each other (or in the same direction) to scan an array/string in O(n) without extra space. Works best when the input is sorted or when you compare ends.

## How to recognize it
- Input is sorted (or you can sort it)
- Find a pair/triplet with a target sum
- Palindromes / comparing from both ends
- In-place removal, partitioning, or compacting of an array

## How to approach it
1. Decide the type: opposite ends (l=0, r=n-1) or same direction (slow/fast write pointer).
2. Define what each pointer means and what the loop invariant is.
3. Decide the rule: which pointer moves, and why moving it can never skip the answer.
4. Handle duplicates if the problem asks for unique results.

## Template (the skeleton, not a solution)
```python
l, r = 0, len(nums) - 1
while l < r:
    s = nums[l] + nums[r]
    if s == target: ...
    elif s < target: l += 1   # need bigger
    else: r -= 1              # need smaller
```

## Common mistakes
- Forgetting to sort first.
- Infinite loops: every branch must move at least one pointer.
- Not skipping duplicates in 3Sum-style problems.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Easy | [`p0125_valid_palindrome.py`](p0125_valid_palindrome.py) |
| 167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Medium | [`p0167_two_sum_ii_input_array_is_sorted.py`](p0167_two_sum_ii_input_array_is_sorted.py) |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Medium | [`p0015_3sum.py`](p0015_3sum.py) |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Medium | [`p0011_container_with_most_water.py`](p0011_container_with_most_water.py) |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | [`p0026_remove_duplicates_from_sorted_array.py`](p0026_remove_duplicates_from_sorted_array.py) |
| 283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Easy | [`p0283_move_zeroes.py`](p0283_move_zeroes.py) |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium | [`p0075_sort_colors.py`](p0075_sort_colors.py) |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Hard | [`p0042_trapping_rain_water.py`](p0042_trapping_rain_water.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 125. Valid Palindrome (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Compare characters from both ends.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Skip non-alphanumeric characters with inner while loops; compare lowercase.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 167. Two Sum II - Input Array Is Sorted (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

The array is sorted. If a sum is too small, which pointer should move?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

l at start, r at end; move l right if too small, r left if too big.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 15. 3Sum (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Fix one number, then the rest is a problem you already solved.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Sort; for each i, run Two Sum II on the rest. Skip equal neighbors to avoid duplicates.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 11. Container With Most Water (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Area is limited by the shorter line.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Moving the taller line inward can never help; always move the shorter one.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 26. Remove Duplicates from Sorted Array (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

One pointer reads, one pointer writes.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Write nums[i] only when it differs from the last written value.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 283. Move Zeroes (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Same idea as 'read pointer / write pointer'.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Copy or swap each non-zero to the write position, then advance it.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 75. Sort Colors (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

You can do it in one pass with three regions.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Dutch National Flag: low, mid, high pointers. Be careful not to advance mid after swapping with high.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 42. Trapping Rain Water (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Water above i = min(max left, max right) - height[i].

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Two pointers: process the side whose running max is smaller, because that side's bound is known.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

