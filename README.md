# LeetCode by Patterns

A guided path through **166 hand-picked LeetCode problems** grouped into **23 patterns**.
The goal is not to memorize solutions. It's to learn to *recognize* a pattern and *build* the solution yourself.

## Roadmap
Do the patterns roughly in this order. Each one builds on the earlier ones.

| # | Pattern | Problems | Easy / Medium / Hard |
|---|---|---|---|
| 1 | [Arrays & Hashing](patterns/01_arrays_hashing/README.md) | 8 | 3 / 5 / 0 |
| 2 | [Two Pointers](patterns/02_two_pointers/README.md) | 8 | 3 / 4 / 1 |
| 3 | [Sliding Window](patterns/03_sliding_window/README.md) | 8 | 1 / 5 / 2 |
| 4 | [Prefix Sum](patterns/04_prefix_sum/README.md) | 6 | 2 / 4 / 0 |
| 5 | [Stack & Monotonic Stack](patterns/05_stack/README.md) | 7 | 2 / 4 / 1 |
| 6 | [Binary Search](patterns/06_binary_search/README.md) | 8 | 2 / 5 / 1 |
| 7 | [Linked List (Fast & Slow, Reversal)](patterns/07_linked_list/README.md) | 12 | 4 / 7 / 1 |
| 8 | [Cyclic Sort](patterns/08_cyclic_sort/README.md) | 4 | 2 / 1 / 1 |
| 9 | [Trees: DFS (Recursion)](patterns/09_trees_dfs/README.md) | 12 | 6 / 4 / 2 |
| 10 | [Trees: BFS (Level Order)](patterns/10_trees_bfs/README.md) | 6 | 2 / 4 / 0 |
| 11 | [Trie (Prefix Tree)](patterns/11_trie/README.md) | 4 | 0 / 3 / 1 |
| 12 | [Heap / Top K / K-way Merge](patterns/12_heap/README.md) | 8 | 2 / 4 / 2 |
| 13 | [Intervals](patterns/13_intervals/README.md) | 6 | 0 / 5 / 1 |
| 14 | [Greedy](patterns/14_greedy/README.md) | 7 | 0 / 7 / 0 |
| 15 | [Backtracking](patterns/15_backtracking/README.md) | 10 | 0 / 9 / 1 |
| 16 | [Graphs: BFS / DFS](patterns/16_graphs/README.md) | 8 | 0 / 7 / 1 |
| 17 | [Topological Sort](patterns/17_topological_sort/README.md) | 5 | 0 / 5 / 0 |
| 18 | [Union Find (Disjoint Set)](patterns/18_union_find/README.md) | 5 | 0 / 5 / 0 |
| 19 | [Advanced Graphs (Dijkstra / Shortest Paths)](patterns/19_advanced_graphs/README.md) | 4 | 0 / 3 / 1 |
| 20 | [Dynamic Programming: 1D](patterns/20_dp_1d/README.md) | 11 | 2 / 9 / 0 |
| 21 | [Dynamic Programming: 2D](patterns/21_dp_2d/README.md) | 9 | 0 / 7 / 2 |
| 22 | [Bit Manipulation](patterns/22_bit_manipulation/README.md) | 5 | 4 / 1 / 0 |
| 23 | [Math & Matrix](patterns/23_math_matrix/README.md) | 5 | 1 / 4 / 0 |

## How to practice each problem (the workflow)
1. **Read the pattern guide** (`patterns/XX_name/README.md`) before starting that pattern.
2. **Open the problem** on LeetCode (link in the table) and its `.py` file in VS Code.
3. **Fill in the THINK section** at the top of the file *before* writing code.
4. **Try for 20–30 minutes.** Struggling is where the learning happens.
5. **Stuck?** Open Hint 1 in the pattern README. Wait 10 minutes. Then Hint 2.
6. **Still stuck?** Ask Claude for a hint (see below).
7. **Submit on LeetCode.** Paste your accepted code into the file.
8. **Tick it off** in `PROGRESS.md`, then `git commit`.
9. **Revisit** problems marked 🔁 after 3 days and again after 1 week, from a blank file.

## Asking Claude for help (ideas, not solutions)
Paste something like this:

```
I'm on LeetCode {number} ({title}), pattern: {pattern}.
My current idea: ...
Where I'm stuck: ...
My code so far (optional): ...
Please give me ONE hint only, not the solution.
```

The more you show of your own thinking, the better the hint can be.

## VS Code setup
1. Install [VS Code](https://code.visualstudio.com/), [Python 3](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads).
2. Open this folder: **File → Open Folder…** and choose `leetcode-patterns`.
3. Accept the recommended extensions when VS Code asks (Python, and optionally the LeetCode extension).
4. To read a guide nicely, open a `README.md` and press **Ctrl+Shift+V** (Mac: **Cmd+Shift+V**) for the preview, where hints become clickable.
5. To run a file: open it and press **F5** or click ▶ in the top right. Or in the terminal (**Ctrl+`**): `python patterns/01_arrays_hashing/p0001_two_sum.py`.
6. See your stats: `python scripts/progress.py`.

## Using another language?
The `.py` files are only stubs. You can create `.java`, `.cpp` or `.js` files next to them instead.
