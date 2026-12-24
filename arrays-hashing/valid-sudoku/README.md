# Valid Sudoku

**Source:** LeetCode
**Difficulty:** Medium
**Pattern:** Hash Set

## Approach

I loop through the board with `i` and `j`. For each `i`:

* `rowset` tracks the numbers in row `i`, checked with `board[i][j]`.
* `colset` tracks the numbers in column `i`, checked with `board[j][i]` (the indexes are swapped to walk down the column).

For the 3×3 boxes, I keep a dictionary called `boxes`. Each cell's box is labelled `(i // 3, j // 3)`, and each label maps to a set of numbers already seen in that box.

I skip empty cells (`"."`). If a number is already in its row set, column set or box set, the board is invalid, so I return `False`. If I finish the whole board, I return `True`.

## Complexity

* **Time:** O(1). The board is always 9×9, so the work never grows. (For an n×n board it would be O(n²).)
* **Space:** O(1), for the same reason.

## Lesson

`// 3` turns any row or column number into a box number, so `(i // 3, j // 3)` names each 3×3 box. Swapping the indexes (`board[j][i]`) lets the same loop check columns as well as rows.