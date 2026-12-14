# 14. Greedy

## What is this pattern?
Make the locally best choice at each step and never revisit it. It only works when you can argue that the local choice never hurts the final answer, so always try to find a counterexample first.

## How to recognize it
- 'Minimum number of ...' with a simple ordering
- Reachability (jump games)
- Partitioning based on last occurrence
- Kadane-style running best

## How to approach it
1. Find a candidate greedy rule.
2. Try to break it with a small counterexample.
3. If it survives, explain why (exchange argument).
4. If it breaks, the problem is probably DP.

## Template (the skeleton, not a solution)
```python
best = cur = nums[0]          # Kadane's
for x in nums[1:]:
    cur = max(x, cur + x)
    best = max(best, cur)
```

## Common mistakes
- Using greedy where DP is needed (e.g. coin change with arbitrary coins).

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | [`p0053_maximum_subarray.py`](p0053_maximum_subarray.py) |
| 55 | [Jump Game](https://leetcode.com/problems/jump-game/) | Medium | [`p0055_jump_game.py`](p0055_jump_game.py) |
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | [`p0045_jump_game_ii.py`](p0045_jump_game_ii.py) |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium | [`p0134_gas_station.py`](p0134_gas_station.py) |
| 846 | [Hand of Straights](https://leetcode.com/problems/hand-of-straights/) | Medium | [`p0846_hand_of_straights.py`](p0846_hand_of_straights.py) |
| 763 | [Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium | [`p0763_partition_labels.py`](p0763_partition_labels.py) |
| 678 | [Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string/) | Medium | [`p0678_valid_parenthesis_string.py`](p0678_valid_parenthesis_string.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 53. Maximum Subarray (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

When is a running sum no longer worth keeping?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Kadane: restart when the running sum would be negative.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 55. Jump Game (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Track the farthest index you can reach.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

If i ever exceeds the farthest reach, you're stuck.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 45. Jump Game II (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Think of BFS levels: the range reachable with j jumps.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

When i reaches the end of the current range, jump++ and extend to the farthest seen.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 134. Gas Station (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

If total gas < total cost, it's impossible.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

If the tank goes negative at i, no start before i works; start at i+1.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 846. Hand of Straights (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

The smallest card must start a group.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Count cards; repeatedly start a group at the smallest remaining card.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 763. Partition Labels (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

A partition must extend to the last occurrence of every letter in it.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Record last index per letter; cut when i equals the running max last index.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 678. Valid Parenthesis String (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Track a range of possible open counts, not one value.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Keep (lo, hi) open counts; '*' widens the range; clamp lo at 0; fail if hi < 0.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

