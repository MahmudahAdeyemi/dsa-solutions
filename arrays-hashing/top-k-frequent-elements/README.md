# Top K Frequent Elements

**Source:** LeetCode
**Difficulty:** Medium
**Pattern:** Hash Map + Sorting

## Approach

I use a dictionary to count how many times each number appears.

Then I sort the dictionary's items by their count, from highest to lowest, using `sorted()` with `key=lambda x: x[1]` and `reverse=True`.

Finally, I take the first `k` items and return only the numbers, not their counts.

## Complexity

* **Time:** O(n log n), because sorting the unique numbers is the slowest step.
* **Space:** O(n) for the dictionary.

## Lesson

Counting with a hash map, then sorting by a `key`, is a simple way to find the most common items. It can be made faster (O(n)) with bucket sort, which avoids sorting altogether.