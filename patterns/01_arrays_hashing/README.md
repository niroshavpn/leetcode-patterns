# 1. Arrays & Hashing

## What is this pattern?
Use a hash map / hash set to remember what you've seen so lookups become O(1) instead of O(n). This turns many O(n^2) brute-force loops into a single O(n) pass.

## How to recognize it
- You need to check 'have I seen X before?'
- Counting frequencies of elements or characters
- Finding pairs that satisfy a condition (complement lookups)
- Grouping items by some shared 'signature'

## How to approach it
1. Write the brute force first (usually nested loops).
2. Ask: what is the inner loop *searching* for? Can a hash map answer that in O(1)?
3. Decide what the key is and what the value is (count? index? list?).
4. Do one pass, updating the map as you go (or build it first, then query).

## Template (the skeleton, not a solution)
```python
seen = {}                    # value -> index / count / list
for i, x in enumerate(nums):
    need = target - x        # whatever you are searching for
    if need in seen:
        ...                  # found it
    seen[x] = i
```

## Common mistakes
- Inserting into the map before checking (can match an element with itself).
- Using a list as a dict key: convert to a tuple first.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Easy | [`p0217_contains_duplicate.py`](p0217_contains_duplicate.py) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | [`p0242_valid_anagram.py`](p0242_valid_anagram.py) |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Easy | [`p0001_two_sum.py`](p0001_two_sum.py) |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Medium | [`p0049_group_anagrams.py`](p0049_group_anagrams.py) |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | [`p0347_top_k_frequent_elements.py`](p0347_top_k_frequent_elements.py) |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Medium | [`p0238_product_of_array_except_self.py`](p0238_product_of_array_except_self.py) |
| 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Medium | [`p0036_valid_sudoku.py`](p0036_valid_sudoku.py) |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | [`p0128_longest_consecutive_sequence.py`](p0128_longest_consecutive_sequence.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 217. Contains Duplicate (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

What data structure answers 'have I seen this number?' instantly?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Walk once; before adding each number, check membership.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 242. Valid Anagram (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Two words are anagrams if something about their letters is identical.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Compare letter counts (a map or a size-26 array).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 1. Two Sum (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

For each number x, you know exactly what partner you need.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Store number -> index as you go; check if target - x is already stored.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 49. Group Anagrams (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

All anagrams share one 'signature'. What could it be?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Use the sorted word (or a 26-count tuple) as a dict key mapping to a list.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 347. Top K Frequent Elements (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Count first. Then the question is how to pick the k largest counts.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

A frequency can be at most n, so try buckets indexed by frequency (or a heap).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 238. Product of Array Except Self (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

The answer at i = (product of everything left of i) x (product of everything right of i).

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Build prefix products in one pass, then multiply by suffix products in a backward pass.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 36. Valid Sudoku (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Each row, column and 3x3 box needs its own 'seen' set.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Box index can be computed as (r // 3, c // 3).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 128. Longest Consecutive Sequence (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Put everything in a set. How do you know a number *starts* a sequence?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Only count upward from x when x - 1 is NOT in the set.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

