# 23. Math & Matrix

## What is this pattern?
Matrix traversal and in-place transforms, plus a few math tricks. Most of these are about careful index handling.

## How to recognize it
- Rotate / spiral / transform a matrix in place
- Cycle detection on number sequences
- Fast exponentiation

## How to approach it
1. Draw a 3x3 and 4x4 example and track indices.
2. Use boundary variables (top, bottom, left, right) for spirals.
3. Look for decompositions (rotate = transpose + reverse).

## Template (the skeleton, not a solution)
```python
top, bottom, left, right = 0, R - 1, 0, C - 1
while top <= bottom and left <= right:
    # walk right, down, left, up; then shrink the bounds
    ...
```

## Common mistakes
- Double-processing the last row/column in spiral order.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | [`p0048_rotate_image.py`](p0048_rotate_image.py) |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | [`p0054_spiral_matrix.py`](p0054_spiral_matrix.py) |
| 73 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | Medium | [`p0073_set_matrix_zeroes.py`](p0073_set_matrix_zeroes.py) |
| 202 | [Happy Number](https://leetcode.com/problems/happy-number/) | Easy | [`p0202_happy_number.py`](p0202_happy_number.py) |
| 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium | [`p0050_pow_x_n.py`](p0050_pow_x_n.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 48. Rotate Image (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Rotating 90 degrees can be done with two simpler operations.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Transpose, then reverse each row.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 54. Spiral Matrix (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Track four boundaries.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Go right, down, left, up; shrink the boundary after each side; check bounds before left/up.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 73. Set Matrix Zeroes (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

For O(1) space, store markers inside the matrix itself.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Use the first row and first column as flags; handle them separately at the end.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 202. Happy Number (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Either it reaches 1 or it loops forever.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Detect the loop with a set or with fast & slow pointers.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 50. Pow(x, n) (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

x^n = (x^(n/2))^2.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Recursive fast power; handle odd n and negative n.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

