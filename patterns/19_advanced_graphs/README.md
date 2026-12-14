# 19. Advanced Graphs (Dijkstra / Shortest Paths)

## What is this pattern?
For weighted graphs, BFS isn't enough. Dijkstra uses a min-heap to always expand the closest unfinished node (non-negative weights). Bellman-Ford handles 'at most k edges'.

## How to recognize it
- Weighted edges, cheapest/fastest path
- 'Minimum effort / time / cost' to reach somewhere
- Path limited to k stops

## How to approach it
1. Build adjacency list with weights.
2. dist = inf everywhere, dist[src] = 0; heap = [(0, src)].
3. Pop the smallest; skip if outdated; relax neighbors.
4. For k-stop limits use Bellman-Ford for k+1 rounds on a copy of dist.

## Template (the skeleton, not a solution)
```python
import heapq
dist = {src: 0}
heap = [(0, src)]
while heap:
    d, u = heapq.heappop(heap)
    if d > dist.get(u, float("inf")): continue
    for v, w in adj[u]:
        if d + w < dist.get(v, float("inf")):
            dist[v] = d + w
            heapq.heappush(heap, (d + w, v))
```

## Common mistakes
- Not skipping stale heap entries.
- Using Dijkstra with negative weights.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium | [`p0743_network_delay_time.py`](p0743_network_delay_time.py) |
| 787 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | [`p0787_cheapest_flights_within_k_stops.py`](p0787_cheapest_flights_within_k_stops.py) |
| 1631 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Medium | [`p1631_path_with_minimum_effort.py`](p1631_path_with_minimum_effort.py) |
| 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Hard | [`p0778_swim_in_rising_water.py`](p0778_swim_in_rising_water.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 743. Network Delay Time (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Time for everyone to receive = the farthest shortest path.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Dijkstra from k; answer = max distance (or -1 if a node is unreachable).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 787. Cheapest Flights Within K Stops (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Plain Dijkstra ignores the stop limit.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Bellman-Ford for k+1 rounds, relaxing from a copy of the previous round's prices.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 1631. Path With Minimum Effort (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Path cost = the max step, not the sum.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Dijkstra where the new cost is max(current, step difference). Binary search + BFS also works.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 778. Swim in Rising Water (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

You need a path minimizing the maximum height.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Dijkstra/heap keyed by max elevation so far, same idea as Minimum Effort.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

