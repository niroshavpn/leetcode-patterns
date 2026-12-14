# 5. Stack & Monotonic Stack

## What is this pattern?
A stack handles 'most recent unmatched thing' problems (brackets, expressions). A monotonic stack (kept increasing or decreasing) finds the next/previous greater or smaller element for every item in O(n).

## How to recognize it
- Matching pairs: brackets, tags
- Evaluate expressions
- 'Next greater element', 'how many days until warmer'
- Spans and histogram areas

## How to approach it
1. Ask: when I see a new element, which previous elements does it 'resolve'?
2. Keep unresolved items (often indices) on the stack.
3. Pop while the new element resolves the top; record answers on pop.
4. Push the new element.

## Template (the skeleton, not a solution)
```python
stack = []                       # indices, values decreasing
for i, x in enumerate(nums):
    while stack and nums[stack[-1]] < x:
        j = stack.pop()
        ans[j] = i - j              # x is j's next greater
    stack.append(i)
```

## Common mistakes
- Pushing values when you needed indices.
- Forgetting to process what remains on the stack at the end.

## Problems (do them in order)
| # | Problem | Difficulty | Your file |
|---|---|---|---|
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Easy | [`p0020_valid_parentheses.py`](p0020_valid_parentheses.py) |
| 155 | [Min Stack](https://leetcode.com/problems/min-stack/) | Medium | [`p0155_min_stack.py`](p0155_min_stack.py) |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Medium | [`p0150_evaluate_reverse_polish_notation.py`](p0150_evaluate_reverse_polish_notation.py) |
| 496 | [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Easy | [`p0496_next_greater_element_i.py`](p0496_next_greater_element_i.py) |
| 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Medium | [`p0739_daily_temperatures.py`](p0739_daily_temperatures.py) |
| 853 | [Car Fleet](https://leetcode.com/problems/car-fleet/) | Medium | [`p0853_car_fleet.py`](p0853_car_fleet.py) |
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | [`p0084_largest_rectangle_in_histogram.py`](p0084_largest_rectangle_in_histogram.py) |

---

## Hints
Open **one hint at a time**. Give yourself at least 10 more minutes after each hint before opening the next.

### 20. Valid Parentheses (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

The most recent open bracket must close first.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Push opens; on a close, the top must be its matching open.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 155. Min Stack (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

getMin must be O(1) even after pops.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Store the minimum-so-far alongside each pushed value.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 150. Evaluate Reverse Polish Notation (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Operators apply to the last two numbers.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Pop two, apply, push the result. Watch operand order and truncation toward zero.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 496. Next Greater Element I (Easy)

<details><summary>💡 Hint 1 (small nudge)</summary>

Compute next greater for every number in nums2 once.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Monotonic decreasing stack over nums2, store results in a map.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 739. Daily Temperatures (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Each day waits for the first warmer day.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Decreasing stack of indices; a warmer day pops and answers colder days.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 853. Car Fleet (Medium)

<details><summary>💡 Hint 1 (small nudge)</summary>

Sort cars by position. Compute each car's arrival time.

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Going from closest to target backward, a car that arrives later than the fleet ahead starts a new fleet.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

### 84. Largest Rectangle in Histogram (Hard)

<details><summary>💡 Hint 1 (small nudge)</summary>

For each bar, how far can it extend left and right?

</details>

<details><summary>💡 Hint 2 (bigger push)</summary>

Increasing stack; when a bar is popped, the current index is its right limit and the new top is its left limit.

</details>

Still stuck after both hints? Ask Claude (see the root README for how).

