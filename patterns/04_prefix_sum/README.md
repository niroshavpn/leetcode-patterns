# 4. Prefix Sum

## What is this pattern?
Precompute running totals so that the sum of any range [i, j] is prefix[j+1] - prefix[i] in O(1). Combined with a hash map, it finds subarrays with a target sum even when negatives exist.

## How to recognize it
- Many range-sum queries
- 'Subarray sum equals k' (with negatives, so sliding window fails)
- 'Divisible by k' / modulo conditions on subarrays
- Balance points like a pivot index

## How to approach it
1. Define prefix[i] = sum of the first i elements (prefix[0] = 0).
2. Range sum (i..j) = prefix[j+1] - prefix[i].
3. For 'count subarrays with sum k': as you scan, count how many earlier prefixes equal current - k.
4. Seed the map with {0: 1} so subarrays starting at index 0 are counted.

## Template (the skeleton, not a solution)
```python
count = {0: 1}
cur = 0
for x in nums:
    cur += x
    ans += count.get(cur - k, 0)
    count[cur] = count.get(cur, 0) + 1
```

## Common mistakes
- Forgetting the {0: 1} seed.
- Off-by-one between prefix indices and array indices.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 303 | [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | Easy | [`p0303_range_sum_query_immutable.py`](p0303_range_sum_query_immutable.py) |
| 724 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | Easy | [`p0724_find_pivot_index.py`](p0724_find_pivot_index.py) |
| 560 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | [`p0560_subarray_sum_equals_k.py`](p0560_subarray_sum_equals_k.py) |
| 523 | [Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/) | Medium | [`p0523_continuous_subarray_sum.py`](p0523_continuous_subarray_sum.py) |
| 974 | [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | [`p0974_subarray_sums_divisible_by_k.py`](p0974_subarray_sums_divisible_by_k.py) |
| 304 | [Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | Medium | [`p0304_range_sum_query_2d_immutable.py`](p0304_range_sum_query_2d_immutable.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 303. Range Sum Query - Immutable (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Do work once in the constructor so each query is O(1).

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Store prefix sums; answer = prefix[right+1] - prefix[left].

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 724. Find Pivot Index (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Left sum + nums[i] + right sum = total.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Keep a running left sum; right = total - left - nums[i].

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 560. Subarray Sum Equals K (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Negatives exist, so sliding window does not work.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Count earlier prefix sums equal to current - k with a hash map.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 523. Continuous Subarray Sum (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

If two prefix sums have the same remainder mod k, what's between them?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Map remainder -> earliest index; check length >= 2.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 974. Subarray Sums Divisible by K (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Same remainder idea, but now count.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Count remainders; watch out for negative remainders in some languages.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 304. Range Sum Query 2D - Immutable (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Extend prefix sums to two dimensions.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Use inclusion-exclusion: big rectangle minus two strips plus the doubly-removed corner.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

