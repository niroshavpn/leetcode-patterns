# 7. Linked List (Fast & Slow, Reversal)

## What is this pattern?
Pointer manipulation on nodes. Two key tricks: fast & slow pointers (find middle, detect cycles) and in-place reversal (flip next pointers). A dummy head node removes most edge cases.

## How to recognize it
- Linked list input
- Cycle detection or 'find the middle'
- Reverse whole list or part of it
- Merge or reorder lists

## How to approach it
1. Draw the nodes and arrows on paper first.
2. Use a dummy node when the head may change.
3. For reversal track prev, cur, nxt.
4. For middle or cycle: slow moves 1, fast moves 2.

## Template (the skeleton, not a solution)
```python
prev, cur = None, head
while cur:
    nxt = cur.next
    cur.next = prev
    prev, cur = cur, nxt
return prev                      # new head
```

## Common mistakes
- Losing the rest of the list (save next first).
- Null pointer errors in fast.next.next.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Easy | [`p0206_reverse_linked_list.py`](p0206_reverse_linked_list.py) |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Easy | [`p0021_merge_two_sorted_lists.py`](p0021_merge_two_sorted_lists.py) |
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | [`p0141_linked_list_cycle.py`](p0141_linked_list_cycle.py) |
| 876 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | [`p0876_middle_of_the_linked_list.py`](p0876_middle_of_the_linked_list.py) |
| 143 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Medium | [`p0143_reorder_list.py`](p0143_reorder_list.py) |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | [`p0019_remove_nth_node_from_end_of_list.py`](p0019_remove_nth_node_from_end_of_list.py) |
| 142 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Medium | [`p0142_linked_list_cycle_ii.py`](p0142_linked_list_cycle_ii.py) |
| 287 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Medium | [`p0287_find_the_duplicate_number.py`](p0287_find_the_duplicate_number.py) |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Medium | [`p0002_add_two_numbers.py`](p0002_add_two_numbers.py) |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | [`p0138_copy_list_with_random_pointer.py`](p0138_copy_list_with_random_pointer.py) |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Medium | [`p0146_lru_cache.py`](p0146_lru_cache.py) |
| 25 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | [`p0025_reverse_nodes_in_k_group.py`](p0025_reverse_nodes_in_k_group.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 206. Reverse Linked List (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

You need three pointers.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

prev, cur, nxt; flip cur.next each step.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 21. Merge Two Sorted Lists (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Build the result behind a dummy node.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Attach the smaller head each step; attach the leftover at the end.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 141. Linked List Cycle (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Can you do it in O(1) space?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Fast & slow pointers meet if and only if there's a cycle.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 876. Middle of the Linked List (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

If one pointer moves twice as fast...

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

When fast reaches the end, slow is in the middle.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 143. Reorder List (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

This is three smaller problems combined.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Find middle, reverse the second half, merge the two halves alternately.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 19. Remove Nth Node From End of List (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Can you do it in one pass?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Advance one pointer n steps, then move both until the first hits the end. Use a dummy.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 142. Linked List Cycle II (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

First detect the cycle with fast & slow.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

After they meet, restart one at head; move both by one; they meet at the cycle start.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 287. Find the Duplicate Number (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Treat nums[i] as a 'next pointer'.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

It becomes Linked List Cycle II on indices.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 2. Add Two Numbers (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Digits are already in reverse order, like grade-school addition.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Walk both lists with a carry; continue while either list or carry remains.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 138. Copy List with Random Pointer (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Random pointers may point to nodes you haven't copied yet.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Map old node -> new node in a first pass; wire next/random in a second.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 146. LRU Cache (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Need O(1) lookup AND O(1) 'move to most recent'.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Hash map + doubly linked list (with dummy head and tail).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 25. Reverse Nodes in k-Group (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Reverse one group of k at a time.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Check k nodes exist, reverse them, reconnect the previous group's tail to the new head.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

