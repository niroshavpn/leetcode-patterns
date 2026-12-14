# 13. Intervals

## What is this pattern?
Problems about ranges [start, end]. Almost always: sort by start (or end), then sweep once, comparing the current interval with the last one you kept.

## How to recognize it
- Input is a list of [start, end] pairs
- Merge, insert, overlap, remove the fewest
- Meetings, rooms, schedules, balloons

## How to approach it
1. Sort by start (for merging) or by end (for greedy 'keep the most').
2. Two intervals overlap when a.start <= b.end and b.start <= a.end.
3. Sweep and compare with the last kept interval.

## Template (the skeleton, not a solution)
```python
intervals.sort()
merged = []
for s, e in intervals:
    if merged and s <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], e)
    else:
        merged.append([s, e])
```

## Common mistakes
- Off-by-one on touching endpoints (is [1,2],[2,3] overlapping? Read the problem).
- Not using max() when extending.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Medium | [`p0056_merge_intervals.py`](p0056_merge_intervals.py) |
| 57 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | [`p0057_insert_interval.py`](p0057_insert_interval.py) |
| 435 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | [`p0435_non_overlapping_intervals.py`](p0435_non_overlapping_intervals.py) |
| 452 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Medium | [`p0452_minimum_number_of_arrows_to_burst_balloons.py`](p0452_minimum_number_of_arrows_to_burst_balloons.py) |
| 986 | [Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) | Medium | [`p0986_interval_list_intersections.py`](p0986_interval_list_intersections.py) |
| 1851 | [Minimum Interval to Include Each Query](https://leetcode.com/problems/minimum-interval-to-include-each-query/) | Hard | [`p1851_minimum_interval_to_include_each_query.py`](p1851_minimum_interval_to_include_each_query.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 56. Merge Intervals (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Sorting makes overlapping intervals neighbors.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Compare each interval with the last merged one.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 57. Insert Interval (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

The list is already sorted.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Three phases: add those ending before, merge overlapping ones, add the rest.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 435. Non-overlapping Intervals (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

To keep the most intervals, which one should you keep when two overlap?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Sort by end; keep the one that ends earliest.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 452. Minimum Number of Arrows to Burst Balloons (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Very similar to Non-overlapping Intervals.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Sort by end; shoot at the end of the first balloon; new arrow only when a balloon starts after it.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 986. Interval List Intersections (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Both lists are sorted. Use two pointers.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Intersection = [max(starts), min(ends)] if valid; advance whichever interval ends first.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 1851. Minimum Interval to Include Each Query (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Process queries in sorted order.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Sort intervals and queries; push intervals that started into a heap by size; pop those that ended.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

