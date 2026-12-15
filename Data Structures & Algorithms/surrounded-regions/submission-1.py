from collections import deque
class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        nr, nc = len(board), len(board[0])
        queue = deque()

        if not board:
            return
        if nr == 1 or nc == 1:
            return

        for c in range(nc):
            if board[0][c] == "O":
                board[0][c] = 5
                queue.append((0,c))
            if board[nr-1][c] == "O":
                board[nr-1][c] = 5
                queue.append((nr-1,c))

        for r in range(1, nr-1):
            if board[r][0] == "O":
                board[r][0] = 5
                queue.append((r,0))
            if board[r][nc-1] == "O":
                board[r][nc-1] = 5
                queue.append((r,nc-1))

        while queue:
            r, c = queue.popleft()

            for rw, cl in [(0,1), (0,-1), (1,0), (-1,0)]:
                step_row, step_col = rw + r, cl + c

                if 0 <= step_row < nr and 0 <= step_col < nc and board[step_row][step_col] == "O":
                    board[step_row][step_col] = 5
                    queue.append((step_row, step_col))
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == 5:
                    board[r][c] = "O"
                elif board[r][c] == "O":
                    board[r][c] = "X"