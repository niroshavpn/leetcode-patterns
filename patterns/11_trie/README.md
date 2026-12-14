# 11. Trie (Prefix Tree)

## What is this pattern?
A tree where each edge is a character. Lets you insert words and check words or prefixes in O(length of word), and share work across many words with common prefixes.

## How to recognize it
- Prefix search, autocomplete
- Many words checked against the same text or grid
- Wildcard word matching

## How to approach it
1. Node = dict of children + an is_end flag.
2. Insert: walk/create nodes per character, mark end.
3. Search: walk; fail if a child is missing.
4. For grids with many words, put the words in a trie and DFS the grid once.

## Template (the skeleton, not a solution)
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
```

## Common mistakes
- Confusing 'word exists' with 'prefix exists'.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Medium | [`p0208_implement_trie_prefix_tree.py`](p0208_implement_trie_prefix_tree.py) |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Medium | [`p0211_design_add_and_search_words_data_structure.py`](p0211_design_add_and_search_words_data_structure.py) |
| 1268 | [Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | Medium | [`p1268_search_suggestions_system.py`](p1268_search_suggestions_system.py) |
| 212 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | [`p0212_word_search_ii.py`](p0212_word_search_ii.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 208. Implement Trie (Prefix Tree) (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Each node holds children keyed by letter.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

search needs is_end at the final node; startsWith does not.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 211. Design Add and Search Words Data Structure (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

'.' can match any child.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Search recursively; on '.', try every child.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 1268. Search Suggestions System (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Sorting the products first helps a lot.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Trie storing up to 3 words per node, or binary search on the sorted list per prefix.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 212. Word Search II (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

Running Word Search once per word is too slow.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Build a trie of all words; DFS the board while walking the trie; prune used branches.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

