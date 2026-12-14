# 22. Bit Manipulation

## What is this pattern?
Work directly with binary representations. Key facts: x ^ x = 0, x ^ 0 = x, x & (x - 1) removes the lowest set bit, x >> 1 shifts right.

## How to recognize it
- 'Every element appears twice except one'
- Counting set bits
- O(1) space with numbers
- Add without + or -

## How to approach it
1. Write small examples in binary.
2. Look for an XOR cancellation or a per-bit counting trick.
3. In Python, mask with 0xFFFFFFFF to simulate 32-bit ints.

## Template (the skeleton, not a solution)
```python
x & (x - 1)     # drop lowest set bit
x & -x          # isolate lowest set bit
a ^ b ^ a == b  # XOR cancels pairs
```

## Common mistakes
- Python ints are unbounded: negative numbers need 32-bit masking.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 136 | [Single Number](https://leetcode.com/problems/single-number/) | Easy | [`p0136_single_number.py`](p0136_single_number.py) |
| 191 | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Easy | [`p0191_number_of_1_bits.py`](p0191_number_of_1_bits.py) |
| 338 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | [`p0338_counting_bits.py`](p0338_counting_bits.py) |
| 190 | [Reverse Bits](https://leetcode.com/problems/reverse-bits/) | Easy | [`p0190_reverse_bits.py`](p0190_reverse_bits.py) |
| 371 | [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | Medium | [`p0371_sum_of_two_integers.py`](p0371_sum_of_two_integers.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 136. Single Number (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

What happens when you XOR a number with itself?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

XOR everything: pairs cancel out.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 191. Number of 1 Bits (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Check one bit at a time, or drop one set bit at a time.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

n & (n - 1) clears the lowest set bit. Count how many times until 0.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 338. Counting Bits (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Relate i to a number you've already computed.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

bits[i] = bits[i >> 1] + (i & 1).

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 190. Reverse Bits (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Build the result one bit at a time.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

32 times: shift result left, add n's lowest bit, shift n right.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 371. Sum of Two Integers (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

XOR adds without carry; AND finds the carry bits.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Repeat: a, b = a ^ b, (a & b) << 1. In Python, mask to 32 bits.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

