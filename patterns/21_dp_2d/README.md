# 21. Dynamic Programming: 2D

## What is this pattern?
The state needs two variables, like dp[i][j] for 'first i chars of A and first j chars of B', or (index, remaining amount), or grid positions.

## How to recognize it
- Two strings compared (LCS, edit distance)
- Grid paths
- Index + capacity / amount / state (knapsack, stock with states)

## How to approach it
1. Identify the two changing parameters.
2. Define dp[i][j] in words.
3. Recurrence from neighbors (i-1, j), (i, j-1), (i-1, j-1) etc.
4. Draw a small table by hand and fill it.

## Template (the skeleton, not a solution)
```python
dp = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    for j in range(1, m + 1):
        if a[i-1] == b[j-1]:
            dp[i][j] = dp[i-1][j-1] + 1
        else:
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])
```

## Common mistakes
- Index shifts between dp (size n+1) and string (size n).

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | [`p0062_unique_paths.py`](p0062_unique_paths.py) |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | [`p1143_longest_common_subsequence.py`](p1143_longest_common_subsequence.py) |
| 309 | [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | Medium | [`p0309_best_time_to_buy_and_sell_stock_with_cooldown.py`](p0309_best_time_to_buy_and_sell_stock_with_cooldown.py) |
| 518 | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Medium | [`p0518_coin_change_ii.py`](p0518_coin_change_ii.py) |
| 494 | [Target Sum](https://leetcode.com/problems/target-sum/) | Medium | [`p0494_target_sum.py`](p0494_target_sum.py) |
| 97 | [Interleaving String](https://leetcode.com/problems/interleaving-string/) | Medium | [`p0097_interleaving_string.py`](p0097_interleaving_string.py) |
| 72 | [Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium | [`p0072_edit_distance.py`](p0072_edit_distance.py) |
| 312 | [Burst Balloons](https://leetcode.com/problems/burst-balloons/) | Hard | [`p0312_burst_balloons.py`](p0312_burst_balloons.py) |
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | [`p0010_regular_expression_matching.py`](p0010_regular_expression_matching.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 62. Unique Paths (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

You can only come from above or from the left.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

dp[r][c] = dp[r-1][c] + dp[r][c-1].

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 1143. Longest Common Subsequence (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Compare the last characters of the two prefixes.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Match -> 1 + diagonal; else max(up, left).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 309. Best Time to Buy and Sell Stock with Cooldown (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Each day you are in one of a few states.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

States: holding, sold (cooldown), resting. Write transitions between them.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 518. Coin Change II (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Count combinations, not permutations.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Loop coins on the outside, amounts on the inside.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 494. Target Sum (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

State = (index, current sum).

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Memoize on (i, total); or convert to a subset-sum count.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 97. Interleaving String (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

dp[i][j]: can s1[:i] and s2[:j] form s3[:i+j]?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Come from dp[i-1][j] if s1 matches, or from dp[i][j-1] if s2 matches.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 72. Edit Distance (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Three operations map to three neighbor cells.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Equal chars -> diagonal; else 1 + min(insert, delete, replace).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 312. Burst Balloons (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Think about which balloon you burst LAST in a range.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

dp[l][r] = max over k of nums[l-1]*nums[k]*nums[r+1] + dp[l][k-1] + dp[k+1][r].

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 10. Regular Expression Matching (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

'*' means zero or more of the PREVIOUS character.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

dp(i, j): if p[j+1] == '*', either skip 'x*' or use it once if the first chars match.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

