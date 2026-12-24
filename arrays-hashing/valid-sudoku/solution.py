class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        boxes = {}
        for i in range(9):
            colset = set()
            rowset = set()
            for j in range(9):
                if board[i][j] != ".":
                    if board[i][j] in rowset:
                        return False
                    rowset.add(board[i][j])
                if board[j][i] != ".":
                    if board[j][i] in colset:
                        return False
                    colset.add(board[j][i])
                if board[i][j] != ".":
                    box = (i//3,j//3)
                    box_set = boxes.setdefault(box,set())
                    if board[i][j] in box_set:
                        return False
                    box_set.add(board[i][j])

        return True