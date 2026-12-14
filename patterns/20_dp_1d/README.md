# 20. Dynamic Programming: 1D

## What is this pattern?
Break a problem into overlapping subproblems and store their answers. In 1D DP, dp[i] usually means 'the answer for the first i items' or 'the answer ending at i'. Start top-down with memoization, then convert to bottom-up.

## How to recognize it
- 'Number of ways', 'minimum cost', 'maximum value', 'is it possible'
- Choices at each step that affect later steps
- Brute force recursion repeats the same calls

## How to approach it
1. Write the brute-force recursion: f(i) = choices combined.
2. Spot repeated calls; add memoization (@cache).
3. Define the state in words: 'dp[i] = ...'.
4. Write the recurrence, base cases, and the iteration order.
5. Optimize space if dp[i] only uses the last few values.

## Template (the skeleton, not a solution)
```python
from functools import cache
@cache
def f(i):
    if i >= n: return 0               # base case
    take = nums[i] + f(i + 2)
    skip = f(i + 1)
    return max(take, skip)
```

## Common mistakes
- Not writing down what dp[i] MEANS before coding.
- Wrong base cases.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 70 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | [`p0070_climbing_stairs.py`](p0070_climbing_stairs.py) |
| 746 | [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | Easy | [`p0746_min_cost_climbing_stairs.py`](p0746_min_cost_climbing_stairs.py) |
| 198 | [House Robber](https://leetcode.com/problems/house-robber/) | Medium | [`p0198_house_robber.py`](p0198_house_robber.py) |
| 213 | [House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium | [`p0213_house_robber_ii.py`](p0213_house_robber_ii.py) |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | [`p0005_longest_palindromic_substring.py`](p0005_longest_palindromic_substring.py) |
| 91 | [Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium | [`p0091_decode_ways.py`](p0091_decode_ways.py) |
| 322 | [Coin Change](https://leetcode.com/problems/coin-change/) | Medium | [`p0322_coin_change.py`](p0322_coin_change.py) |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | [`p0152_maximum_product_subarray.py`](p0152_maximum_product_subarray.py) |
| 139 | [Word Break](https://leetcode.com/problems/word-break/) | Medium | [`p0139_word_break.py`](p0139_word_break.py) |
| 300 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium | [`p0300_longest_increasing_subsequence.py`](p0300_longest_increasing_subsequence.py) |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium | [`p0416_partition_equal_subset_sum.py`](p0416_partition_equal_subset_sum.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 70. Climbing Stairs (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

To reach step n, where could your last move come from?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

ways(n) = ways(n-1) + ways(n-2).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 746. Min Cost Climbing Stairs (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Same shape as Climbing Stairs, but minimize.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

dp[i] = cost[i] + min(dp[i-1], dp[i-2]).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 198. House Robber (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

At each house: rob it or skip it.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

dp[i] = max(dp[i-1], dp[i-2] + nums[i]).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 213. House Robber II (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

First and last houses can't both be robbed.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Run House Robber twice: without the first house, and without the last.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 5. Longest Palindromic Substring (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Every palindrome has a center.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Expand around each of the 2n-1 centers (single char and between chars).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 91. Decode Ways (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

At position i, you can take one digit or two digits.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

dp[i] = (valid single ? dp[i+1] : 0) + (valid pair ? dp[i+2] : 0). Watch for '0'.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 322. Coin Change (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Greedy fails here. Think about the last coin used.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

dp[a] = 1 + min(dp[a - coin]) over coins; dp[0] = 0.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 152. Maximum Product Subarray (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

A negative number turns the smallest product into the largest.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Track both current max and current min product.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 139. Word Break (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Can the prefix s[:i] be segmented?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

dp[i] is True if some dp[j] is True and s[j:i] is a dictionary word.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 300. Longest Increasing Subsequence (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

dp[i] = length of LIS ending at i.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

O(n^2) checks all j < i. For O(n log n), keep tails and binary search.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 416. Partition Equal Subset Sum (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Target is half of the total. It's a 0/1 knapsack.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Set of reachable sums (or boolean dp) updated per number, iterating sums backwards.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

