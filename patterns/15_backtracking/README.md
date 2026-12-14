# 15. Backtracking

## What is this pattern?
Build candidates step by step (choose, explore, un-choose). It explores a decision tree and prunes branches that can't lead to a valid answer. Used for generating all subsets, permutations, combinations, and constraint puzzles.

## How to recognize it
- 'Return ALL possible ...'
- Subsets, permutations, combinations
- Constraint puzzles (N-Queens, Sudoku, word search)
- Small input size (n <= ~20)

## How to approach it
1. Draw the decision tree for a tiny input.
2. Define state: path so far + where to continue (start index / used set).
3. Base case: record a copy of the path.
4. Loop over choices: choose, recurse, undo.
5. Avoid duplicates by sorting and skipping equal neighbors at the same depth.

## Template (the skeleton, not a solution)
```python
def backtrack(start, path):
    res.append(path[:])            # or only at a base case
    for i in range(start, len(nums)):
        path.append(nums[i])
        backtrack(i + 1, path)
        path.pop()
```

## Common mistakes
- Appending path instead of path[:] (all results end up empty).
- Forgetting to undo the choice.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 78 | [Subsets](https://leetcode.com/problems/subsets/) | Medium | [`p0078_subsets.py`](p0078_subsets.py) |
| 90 | [Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium | [`p0090_subsets_ii.py`](p0090_subsets_ii.py) |
| 39 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Medium | [`p0039_combination_sum.py`](p0039_combination_sum.py) |
| 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Medium | [`p0040_combination_sum_ii.py`](p0040_combination_sum_ii.py) |
| 46 | [Permutations](https://leetcode.com/problems/permutations/) | Medium | [`p0046_permutations.py`](p0046_permutations.py) |
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Medium | [`p0022_generate_parentheses.py`](p0022_generate_parentheses.py) |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | [`p0017_letter_combinations_of_a_phone_number.py`](p0017_letter_combinations_of_a_phone_number.py) |
| 79 | [Word Search](https://leetcode.com/problems/word-search/) | Medium | [`p0079_word_search.py`](p0079_word_search.py) |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium | [`p0131_palindrome_partitioning.py`](p0131_palindrome_partitioning.py) |
| 51 | [N-Queens](https://leetcode.com/problems/n-queens/) | Hard | [`p0051_n_queens.py`](p0051_n_queens.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 78. Subsets (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Each element: include it or not.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Backtrack with a start index; record the path at every node.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 90. Subsets II (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Duplicates in input create duplicate subsets.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Sort; at the same depth, skip nums[i] == nums[i-1] when i > start.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 39. Combination Sum (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

You may reuse a number.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Recurse with the same index i (not i+1) after choosing nums[i]; stop when sum > target.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 40. Combination Sum II (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Each number used once and no duplicate combos.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Sort, recurse with i+1, skip equal neighbors at the same depth.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 46. Permutations (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Order matters now, so no start index.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Track a used set (or swap in place).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 22. Generate Parentheses (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

When can you add '(' and when ')'?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Add '(' if open < n; add ')' if close < open.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 17. Letter Combinations of a Phone Number (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

One choice per digit.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Recurse on index; loop over that digit's letters.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 79. Word Search (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

DFS from every cell matching the first letter.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Mark a cell visited during the path and unmark it when backtracking.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 131. Palindrome Partitioning (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Choose where the next cut goes.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

From start, try every end where s[start:end] is a palindrome, then recurse.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 51. N-Queens (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Place one queen per row.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Track used columns, diagonals (r - c) and anti-diagonals (r + c) in sets.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

