# 10. Trees: BFS (Level Order)

## What is this pattern?
Process a tree level by level using a queue. Taking len(queue) at the start of each loop gives you exactly one level at a time.

## How to recognize it
- 'Level', 'row', 'depth by depth'
- Right side view, zigzag, averages per level
- Shortest/minimum depth (BFS finds the first leaf soonest)

## How to approach it
1. Start with a queue containing root.
2. For each level: size = len(q); pop size nodes; push their children.
3. Collect per-level information while you loop.

## Template (the skeleton, not a solution)
```python
from collections import deque
q = deque([root])
while q:
    level = []
    for _ in range(len(q)):
        node = q.popleft()
        level.append(node.val)
        if node.left: q.append(node.left)
        if node.right: q.append(node.right)
```

## Common mistakes
- Forgetting the empty-tree case.
- Using len(q) inside the for-loop condition after it changes.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Medium | [`p0102_binary_tree_level_order_traversal.py`](p0102_binary_tree_level_order_traversal.py) |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | [`p0199_binary_tree_right_side_view.py`](p0199_binary_tree_right_side_view.py) |
| 103 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Medium | [`p0103_binary_tree_zigzag_level_order_traversal.py`](p0103_binary_tree_zigzag_level_order_traversal.py) |
| 637 | [Average of Levels in Binary Tree](https://leetcode.com/problems/average-of-levels-in-binary-tree/) | Easy | [`p0637_average_of_levels_in_binary_tree.py`](p0637_average_of_levels_in_binary_tree.py) |
| 111 | [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Easy | [`p0111_minimum_depth_of_binary_tree.py`](p0111_minimum_depth_of_binary_tree.py) |
| 116 | [Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/) | Medium | [`p0116_populating_next_right_pointers_in_each_node.py`](p0116_populating_next_right_pointers_in_each_node.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 102. Binary Tree Level Order Traversal (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Queue, one level at a time.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Snapshot len(queue) before processing the level.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 199. Binary Tree Right Side View (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Which node of each level can you see from the right?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Take the last node of each BFS level.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 103. Binary Tree Zigzag Level Order Traversal (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Same as level order, with a twist.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Reverse every other level (or use a deque to append on alternate ends).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 637. Average of Levels in Binary Tree (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Level order again.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Sum the level, divide by its size.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 111. Minimum Depth of Binary Tree (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

BFS stops early naturally.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Return the depth of the first leaf you dequeue.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 116. Populating Next Right Pointers in Each Node (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Within a level, each node points to the next one in the queue.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

For O(1) space: use the already-built next pointers of the level above.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

