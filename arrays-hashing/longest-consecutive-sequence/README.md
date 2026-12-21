# Longest Consecutive Sequence

**Source:** LeetCode
**Difficulty:** Medium
**Pattern:** Hash Set

## Approach

I put all the numbers into a set so I can check if a number exists in O(1) time.

Then, for each number, I only start counting if `num - 1` is **not** in the set. That means this number is the start of a sequence.

From the start, I keep checking whether the next number (`num + 1`) is in the set, and count how long the sequence goes. I keep track of the longest sequence I've seen.

## Complexity

* **Time:** O(n). Each number is counted at most once, because I only start counting from the beginning of a sequence.
* **Space:** O(n) for the set.

## Lesson

Sorting would make this easy but O(n log n). Using a set, and only starting from numbers with no predecessor, avoids repeated work and keeps it O(n).