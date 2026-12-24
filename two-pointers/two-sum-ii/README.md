# Two Sum II – Input Array Is Sorted

**Source:** LeetCode
**Difficulty:** Medium
**Pattern:** Two Pointers

## Approach

I put one pointer at the start of the list (`left`) and one at the end (`right`).

I add the two numbers:

* If the sum equals the target, I return both positions (plus 1, because the answer counts from 1).
* If the sum is too small, I move `left` one step right to get a bigger number.
* If the sum is too big, I move `right` one step left to get a smaller number.

This only works because the list is sorted.

## Complexity

* **Time:** O(n). Each pointer moves at most n steps in total.
* **Space:** O(1). Just two pointers, no extra data structure.

## Lesson

My first attempt used the original Two Sum dictionary method, which passed but used O(n) space. Because this list is sorted, two pointers find the answer without storing anything. I also learned to compare the *sum* with the target, not the two numbers with each other.