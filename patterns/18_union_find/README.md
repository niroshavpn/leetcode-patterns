# 18. Union Find (Disjoint Set)

## What is this pattern?
Tracks which elements belong to the same group, with near-O(1) union and find (using path compression and union by rank). Great for dynamic connectivity and detecting cycles in undirected graphs.

## How to recognize it
- 'Connected components', 'groups', 'provinces'
- Edges arrive one at a time
- Redundant edge / cycle in undirected graph
- Equivalence relations

## How to approach it
1. parent[i] = i initially.
2. find(x): follow parents to the root, compressing the path.
3. union(a, b): attach one root to the other; return False if already same root.

## Template (the skeleton, not a solution)
```python
parent = list(range(n))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb: return False
    parent[ra] = rb
    return True
```

## Common mistakes
- Comparing parent[a] == parent[b] instead of find(a) == find(b).

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 547 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium | [`p0547_number_of_provinces.py`](p0547_number_of_provinces.py) |
| 684 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | [`p0684_redundant_connection.py`](p0684_redundant_connection.py) |
| 990 | [Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) | Medium | [`p0990_satisfiability_of_equality_equations.py`](p0990_satisfiability_of_equality_equations.py) |
| 721 | [Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium | [`p0721_accounts_merge.py`](p0721_accounts_merge.py) |
| 1584 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Medium | [`p1584_min_cost_to_connect_all_points.py`](p1584_min_cost_to_connect_all_points.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 547. Number of Provinces (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Each union of two separate groups reduces the count by one.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Start with n groups; union every connected pair.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 684. Redundant Connection (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Which edge connects two nodes that are already connected?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Union edges in order; the first union that returns False is the answer.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 990. Satisfiability of Equality Equations (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Handle '==' first, then '!='.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Union all equal pairs; then every '!=' pair must have different roots.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 721. Accounts Merge (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Emails are the nodes.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Union all emails within an account; group emails by root; sort each group.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 1584. Min Cost to Connect All Points (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

This is a Minimum Spanning Tree.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Kruskal: sort all edges by distance, union if not connected (or Prim with a heap).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

