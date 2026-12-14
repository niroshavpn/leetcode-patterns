# 16. Graphs: BFS / DFS

## What is this pattern?
Model the problem as nodes and edges (grids are graphs too: each cell connects to 4 neighbors). DFS explores connected regions; BFS finds the shortest path in unweighted graphs.

## How to recognize it
- Grid of cells, islands, regions
- 'Connected', 'reachable', 'spread'
- Shortest number of steps (unweighted) -> BFS
- Clone or traverse an explicit graph

## How to approach it
1. Identify nodes and edges (build an adjacency list if needed).
2. Keep a visited set (or modify the grid).
3. DFS for regions/components, BFS for shortest steps.
4. Multi-source BFS: start the queue with ALL sources.

## Template (the skeleton, not a solution)
```python
def dfs(r, c):
    if r < 0 or c < 0 or r >= R or c >= C or grid[r][c] != "1":
        return
    grid[r][c] = "#"               # mark visited
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        dfs(r + dr, c + dc)
```

## Common mistakes
- Marking visited when popping instead of when pushing (BFS duplicates).
- Recursion depth limits on big grids (use iterative or raise the limit).

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Medium | [`p0200_number_of_islands.py`](p0200_number_of_islands.py) |
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | [`p0695_max_area_of_island.py`](p0695_max_area_of_island.py) |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Medium | [`p0133_clone_graph.py`](p0133_clone_graph.py) |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Medium | [`p0994_rotting_oranges.py`](p0994_rotting_oranges.py) |
| 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | [`p0417_pacific_atlantic_water_flow.py`](p0417_pacific_atlantic_water_flow.py) |
| 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium | [`p0130_surrounded_regions.py`](p0130_surrounded_regions.py) |
| 1091 | [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | Medium | [`p1091_shortest_path_in_binary_matrix.py`](p1091_shortest_path_in_binary_matrix.py) |
| 127 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | [`p0127_word_ladder.py`](p0127_word_ladder.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 200. Number of Islands (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Each DFS/BFS from an unvisited land cell covers one island.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Count how many times you start a new flood fill.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 695. Max Area of Island (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Same as Number of Islands.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Make the DFS return the size of the region.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 133. Clone Graph (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Graphs can have cycles, so you need memory.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Map old node -> clone; DFS/BFS and create clones on first visit.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 994. Rotting Oranges (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

All rotten oranges spread at the same time.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Multi-source BFS starting from every rotten orange; count levels.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 417. Pacific Atlantic Water Flow (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Searching from every cell is slow. Reverse the direction.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

DFS from each ocean's border moving to higher-or-equal cells; answer = intersection.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 130. Surrounded Regions (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Which 'O's can never be captured?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Mark the 'O's connected to the border first; flip everything else.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 1091. Shortest Path in Binary Matrix (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Shortest steps in an unweighted grid -> BFS.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

8 directions; return the BFS level when you reach the corner.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 127. Word Ladder (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Each word is a node; one-letter changes are edges.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

BFS; generate neighbors with wildcard patterns like h*t -> list of words.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

