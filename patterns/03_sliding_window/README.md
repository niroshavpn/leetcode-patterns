# 3. Sliding Window

## What is this pattern?
Maintain a contiguous window [l, r] over an array/string. Expand r to include new items, shrink l when the window becomes invalid. Each element enters and leaves at most once, so it is O(n).

## How to recognize it
- 'Contiguous subarray / substring'
- 'Longest' / 'shortest' / 'max sum' of a window
- A constraint like 'at most k distinct', 'no repeats', 'sum >= target'
- Fixed size k window problems

## How to approach it
1. Decide: fixed-size window or variable-size window?
2. Decide what state the window keeps (sum, counts map, set).
3. Expand r every step; update state.
4. While the window is invalid, shrink l and update state.
5. Record the answer at the right moment (after shrinking for 'longest', while valid for 'shortest').

## Template (the skeleton, not a solution)
```python
l = 0
state = {}
for r, x in enumerate(s):
    add x to state
    while window is invalid:
        remove s[l] from state
        l += 1
    best = max(best, r - l + 1)
```

## Common mistakes
- Updating the answer before the window is valid.
- Forgetting to remove counts that hit zero (when you use len(map)).

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Easy | [`p0121_best_time_to_buy_and_sell_stock.py`](p0121_best_time_to_buy_and_sell_stock.py) |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Medium | [`p0003_longest_substring_without_repeating_characters.py`](p0003_longest_substring_without_repeating_characters.py) |
| 424 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Medium | [`p0424_longest_repeating_character_replacement.py`](p0424_longest_repeating_character_replacement.py) |
| 567 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Medium | [`p0567_permutation_in_string.py`](p0567_permutation_in_string.py) |
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Medium | [`p0209_minimum_size_subarray_sum.py`](p0209_minimum_size_subarray_sum.py) |
| 438 | [Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | [`p0438_find_all_anagrams_in_a_string.py`](p0438_find_all_anagrams_in_a_string.py) |
| 76 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | [`p0076_minimum_window_substring.py`](p0076_minimum_window_substring.py) |
| 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | [`p0239_sliding_window_maximum.py`](p0239_sliding_window_maximum.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 121. Best Time to Buy and Sell Stock (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

For each day as a sell day, what is the best buy day before it?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Track the minimum price so far; profit = price - min_so_far.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 3. Longest Substring Without Repeating Characters (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Window is invalid when a character repeats.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Use a set (or last-index map); shrink from the left until the repeat is gone.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 424. Longest Repeating Character Replacement (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

How many replacements does a window need?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Window length - count of most frequent char must be <= k.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 567. Permutation in String (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

A permutation has exactly the same counts. The window size is fixed.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Slide a window of len(s1) over s2 comparing 26-letter counts.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 209. Minimum Size Subarray Sum (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

All numbers are positive, so growing the window only increases the sum.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Expand r; while sum >= target, record length and shrink l.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 438. Find All Anagrams in a String (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Very similar to Permutation in String.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Fixed window of len(p); record l whenever counts match.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 76. Minimum Window Substring (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Track how many required characters are currently satisfied.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Keep a 'formed' counter; when formed == needed, shrink l as far as possible while recording.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 239. Sliding Window Maximum (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

A heap works, but can you discard elements that can never be the max?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Monotonic deque of indices with decreasing values; pop from the front when out of the window.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

