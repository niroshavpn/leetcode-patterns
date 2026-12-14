# 6. Binary Search

## What is this pattern?
Halve the search space each step for O(log n). It works on sorted arrays, and also on any answer space where a yes/no condition flips exactly once (monotonic predicate), such as 'Can I finish with speed k?'.

## How to recognize it
- Sorted input
- 'Find minimum/maximum value such that ...'
- Rotated sorted arrays
- O(log n) required

## How to approach it
1. Define the search space [lo, hi] (indices or possible answers).
2. Write a predicate that is False...False True...True.
3. Find the first True with lo < hi, mid = (lo + hi) // 2.
4. If predicate(mid): hi = mid, else lo = mid + 1.

## Template (the skeleton, not a solution)
```python
lo, hi = low_answer, high_answer
while lo < hi:
    mid = (lo + hi) // 2
    if ok(mid):
        hi = mid
    else:
        lo = mid + 1
return lo
```

## Common mistakes
- Infinite loop from lo = mid (use mid + 1 or round mid up).
- Wrong bounds on the answer space.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Easy | [`p0704_binary_search.py`](p0704_binary_search.py) |
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | [`p0035_search_insert_position.py`](p0035_search_insert_position.py) |
| 74 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Medium | [`p0074_search_a_2d_matrix.py`](p0074_search_a_2d_matrix.py) |
| 875 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Medium | [`p0875_koko_eating_bananas.py`](p0875_koko_eating_bananas.py) |
| 153 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Medium | [`p0153_find_minimum_in_rotated_sorted_array.py`](p0153_find_minimum_in_rotated_sorted_array.py) |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Medium | [`p0033_search_in_rotated_sorted_array.py`](p0033_search_in_rotated_sorted_array.py) |
| 981 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | Medium | [`p0981_time_based_key_value_store.py`](p0981_time_based_key_value_store.py) |
| 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard | [`p0004_median_of_two_sorted_arrays.py`](p0004_median_of_two_sorted_arrays.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 704. Binary Search (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Classic: compare target with the middle.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Pick one template (lo <= hi or lo < hi) and stay consistent.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 35. Search Insert Position (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

You want the first index whose value is >= target.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

That's the 'first True' template.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 74. Search a 2D Matrix (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

The matrix reads like one sorted array.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Map index k to (k // cols, k % cols).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 875. Koko Eating Bananas (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Binary search on the answer (speed), not on the array.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Predicate: hours needed at speed k <= h. Hours for a pile = ceil(pile / k).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 153. Find Minimum in Rotated Sorted Array (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Compare mid with the right end.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

If nums[mid] > nums[hi], the minimum is to the right of mid.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 33. Search in Rotated Sorted Array (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

At any mid, one half is always sorted.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Find which half is sorted, then check whether target lies inside it.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 981. Time Based Key-Value Store (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Timestamps for a key arrive in increasing order.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Store a list per key; binary search for the last timestamp <= t.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 4. Median of Two Sorted Arrays (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Think of a partition that splits both arrays into left and right halves.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Binary search the cut in the smaller array; the cut is valid when maxLeft <= minRight on both sides.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

