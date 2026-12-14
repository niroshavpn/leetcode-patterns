# 17. Topological Sort

## What is this pattern?
Order nodes of a directed acyclic graph so every edge goes from earlier to later. Kahn's algorithm: repeatedly take nodes with in-degree 0. If you can't process every node, there is a cycle.

## How to recognize it
- Prerequisites / dependencies
- 'Order of tasks / courses'
- Detect a cycle in a directed graph

## How to approach it
1. Build adjacency list and in-degree counts.
2. Queue every node with in-degree 0.
3. Pop, append to order, decrement neighbors' in-degree, push new zeros.
4. If len(order) < n, there's a cycle.

## Template (the skeleton, not a solution)
```python
from collections import deque
q = deque(n for n in range(N) if indeg[n] == 0)
order = []
while q:
    u = q.popleft(); order.append(u)
    for v in adj[u]:
        indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
```

## Common mistakes
- Reversing the edge direction from the problem statement.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Medium | [`p0207_course_schedule.py`](p0207_course_schedule.py) |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | [`p0210_course_schedule_ii.py`](p0210_course_schedule_ii.py) |
| 802 | [Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | Medium | [`p0802_find_eventual_safe_states.py`](p0802_find_eventual_safe_states.py) |
| 1462 | [Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/) | Medium | [`p1462_course_schedule_iv.py`](p1462_course_schedule_iv.py) |
| 310 | [Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/) | Medium | [`p0310_minimum_height_trees.py`](p0310_minimum_height_trees.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 207. Course Schedule (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Can you finish all courses = is there no cycle?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Kahn's algorithm; check whether all courses get processed.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 210. Course Schedule II (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Same as Course Schedule.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Return the processing order (or [] if there's a cycle).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 802. Find Eventual Safe States (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

A node is safe if all its paths end at terminal nodes.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Reverse the edges and run Kahn's starting from terminal nodes (or DFS with 3 colors).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 1462. Course Schedule IV (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

You need reachability between pairs.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Propagate prerequisite sets in topological order (n is small).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 310. Minimum Height Trees (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

The best roots are in the 'center' of the tree.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Peel leaves layer by layer (like Kahn's on degree 1) until <= 2 nodes remain.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

