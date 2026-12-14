# 12. Heap / Top K / K-way Merge

## What is this pattern?
A heap gives the min (or max) element in O(1) and insert/remove in O(log n). Use it for 'top k', for 'k smallest/closest', for merging k sorted streams, and for running medians with two heaps.

## How to recognize it
- 'k largest / smallest / closest / most frequent'
- Merging k sorted lists
- Repeatedly take the current min or max
- Running median

## How to approach it
1. For top-k largest keep a MIN heap of size k (pop when size > k).
2. For k-way merge push the head of every list; pop min, push its next.
3. For a median use a max-heap (low half) + min-heap (high half), keep sizes balanced.

## Template (the skeleton, not a solution)
```python
import heapq
heap = []
for x in nums:
    heapq.heappush(heap, x)
    if len(heap) > k:
        heapq.heappop(heap)     # heap[0] is the k-th largest
```

## Common mistakes
- Python heapq is a MIN heap: push negatives for a max heap.
- Pushing tuples with uncomparable second items (add a tiebreaker).

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy | [`p0703_kth_largest_element_in_a_stream.py`](p0703_kth_largest_element_in_a_stream.py) |
| 1046 | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Easy | [`p1046_last_stone_weight.py`](p1046_last_stone_weight.py) |
| 973 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Medium | [`p0973_k_closest_points_to_origin.py`](p0973_k_closest_points_to_origin.py) |
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | [`p0215_kth_largest_element_in_an_array.py`](p0215_kth_largest_element_in_an_array.py) |
| 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | [`p0621_task_scheduler.py`](p0621_task_scheduler.py) |
| 355 | [Design Twitter](https://leetcode.com/problems/design-twitter/) | Medium | [`p0355_design_twitter.py`](p0355_design_twitter.py) |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | [`p0023_merge_k_sorted_lists.py`](p0023_merge_k_sorted_lists.py) |
| 295 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | [`p0295_find_median_from_data_stream.py`](p0295_find_median_from_data_stream.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 703. Kth Largest Element in a Stream (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

You only care about the k largest numbers.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Keep a min-heap of size k; its top is the answer.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 1046. Last Stone Weight (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

You always need the two heaviest stones.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Max heap (negate values in Python).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 973. K Closest Points to Origin (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

You don't need the actual square root.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Heap of size k keyed by -distance^2.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 215. Kth Largest Element in an Array (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Can you avoid sorting everything?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Min-heap of size k (or Quickselect for average O(n)).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 621. Task Scheduler (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

The most frequent task dictates the layout.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Think in frames of size n+1 built around the max-frequency task (or simulate with a heap + cooldown queue).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 355. Design Twitter (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

The feed is a merge of several sorted tweet lists.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Store tweets with a global timestamp; k-way merge with a heap, limit 10.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 23. Merge k Sorted Lists (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Generalize merging two lists.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Heap of (value, index, node) holding one node from each list.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 295. Find Median from Data Stream (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Split numbers into a smaller half and a larger half.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Max-heap for the low half, min-heap for the high half; rebalance so sizes differ by at most 1.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

