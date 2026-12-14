# 8. Cyclic Sort

## What is this pattern?
When an array holds numbers in the range 1..n (or 0..n), each value has a 'home' index. Swapping values to their homes in O(n) reveals missing or duplicate numbers with O(1) extra space.

## How to recognize it
- Numbers in range 1..n or 0..n
- Find missing / duplicate numbers
- O(1) extra space required

## How to approach it
1. Home of value v is index v - 1 (or v).
2. While nums[i] is not at home and its home holds a different value, swap.
3. Then scan: index i whose value is wrong tells you missing/duplicate.

## Template (the skeleton, not a solution)
```python
i = 0
while i < n:
    j = nums[i] - 1
    if 0 <= j < n and nums[i] != nums[j]:
        nums[i], nums[j] = nums[j], nums[i]
    else:
        i += 1
```

## Common mistakes
- Swapping in a way that loops forever on duplicates (compare values, not indices).

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Easy | [`p0268_missing_number.py`](p0268_missing_number.py) |
| 448 | [Find All Numbers Disappeared in an Array](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/) | Easy | [`p0448_find_all_numbers_disappeared_in_an_array.py`](p0448_find_all_numbers_disappeared_in_an_array.py) |
| 442 | [Find All Duplicates in an Array](https://leetcode.com/problems/find-all-duplicates-in-an-array/) | Medium | [`p0442_find_all_duplicates_in_an_array.py`](p0442_find_all_duplicates_in_an_array.py) |
| 41 | [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | Hard | [`p0041_first_missing_positive.py`](p0041_first_missing_positive.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 268. Missing Number (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

You know what the full sum 0..n should be.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Expected sum - actual sum (or XOR, or cyclic sort).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 448. Find All Numbers Disappeared in an Array (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Values 1..n each have a home index.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Cyclic sort, or mark nums[abs(v)-1] negative; positive positions are missing.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 442. Find All Duplicates in an Array (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Same marking trick as above.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

If the home slot is already negative, you've seen v before.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 41. First Missing Positive (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

The answer is always in 1..n+1.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Place each value in 1..n at its home; first index i with nums[i] != i+1 gives i+1.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

