# 9. Trees: DFS (Recursion)

## What is this pattern?
Solve a tree problem by trusting recursion: assume the function already works for the left and right subtrees, then combine their answers at the current node. Pre/in/post-order decide when you do work.

## How to recognize it
- Tree input; answer depends on subtrees
- Height, depth, diameter, path sums
- BST properties (inorder is sorted)
- Building or serializing trees

## How to approach it
1. Define exactly what dfs(node) returns.
2. Base case: node is None.
3. Get left = dfs(node.left), right = dfs(node.right).
4. Combine. If the global answer differs from the returned value, keep a separate variable (e.g. diameter).

## Template (the skeleton, not a solution)
```python
def dfs(node):
    if not node:
        return 0
    left = dfs(node.left)
    right = dfs(node.right)
    # update a global answer here if needed
    return 1 + max(left, right)
```

## Common mistakes
- Mixing up 'what I return to my parent' with 'the answer for the whole tree'.
- Validating a BST by checking only immediate children.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Easy | [`p0226_invert_binary_tree.py`](p0226_invert_binary_tree.py) |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Easy | [`p0104_maximum_depth_of_binary_tree.py`](p0104_maximum_depth_of_binary_tree.py) |
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Easy | [`p0100_same_tree.py`](p0100_same_tree.py) |
| 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | Easy | [`p0572_subtree_of_another_tree.py`](p0572_subtree_of_another_tree.py) |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Easy | [`p0543_diameter_of_binary_tree.py`](p0543_diameter_of_binary_tree.py) |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Easy | [`p0110_balanced_binary_tree.py`](p0110_balanced_binary_tree.py) |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Medium | [`p0235_lowest_common_ancestor_of_a_binary_search_tree.py`](p0235_lowest_common_ancestor_of_a_binary_search_tree.py) |
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Medium | [`p0098_validate_binary_search_tree.py`](p0098_validate_binary_search_tree.py) |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | [`p0230_kth_smallest_element_in_a_bst.py`](p0230_kth_smallest_element_in_a_bst.py) |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | [`p0105_construct_binary_tree_from_preorder_and_inorder_traversal.py`](p0105_construct_binary_tree_from_preorder_and_inorder_traversal.py) |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | [`p0124_binary_tree_maximum_path_sum.py`](p0124_binary_tree_maximum_path_sum.py) |
| 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard | [`p0297_serialize_and_deserialize_binary_tree.py`](p0297_serialize_and_deserialize_binary_tree.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 226. Invert Binary Tree (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

What happens at a single node?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Swap the children, then recurse on both.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 104. Maximum Depth of Binary Tree (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Depth of a node relates to its children's depths.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

1 + max(left depth, right depth).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 100. Same Tree (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Compare node by node.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Both None -> True; one None or values differ -> False; else recurse both sides.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 572. Subtree of Another Tree (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

You already wrote Same Tree.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

At every node of root, check sameTree(node, subRoot).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 543. Diameter of Binary Tree (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

The longest path passes through some node as its 'top'.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Return height; update a global with left height + right height.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 110. Balanced Binary Tree (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Avoid recomputing heights.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Return -1 for 'unbalanced' so the failure bubbles up.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 235. Lowest Common Ancestor of a Binary Search Tree (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Use the BST ordering.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

If both values are smaller go left, both larger go right, otherwise you're at the split point.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 98. Validate Binary Search Tree (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Checking only parent-child is not enough.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Pass down a (low, high) range each node must lie in.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 230. Kth Smallest Element in a BST (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Which traversal visits a BST in sorted order?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Inorder traversal; stop at the k-th visit.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 105. Construct Binary Tree from Preorder and Inorder Traversal (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Preorder's first value is the root.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Find the root in inorder: left part is the left subtree. Use a value -> index map.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 124. Binary Tree Maximum Path Sum (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Like diameter, but with values (and negatives).

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Return the best single downward branch (ignore negative branches); update global with node + left + right.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 297. Serialize and Deserialize Binary Tree (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Preorder plus explicit null markers is unambiguous.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Serialize with '#' for None; deserialize by consuming tokens recursively in the same order.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

