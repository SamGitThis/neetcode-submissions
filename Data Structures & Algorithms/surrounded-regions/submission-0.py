from collections import deque

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        if not board or not board[0]:
            return

        rows = len(board)
        cols = len(board[0])
        moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        visited = set()

        for start_row in range(rows):
            for start_col in range(cols):
                if (
                    board[start_row][start_col] != "O"
                    or (start_row, start_col) in visited
                ):
                    continue

                queue = deque([(start_row, start_col)])
                visited.add((start_row, start_col))
                region = []
                touches_border = False

                while queue:
                    row, col = queue.popleft()
                    region.append((row, col))

                    if (
                        row == 0
                        or row == rows - 1
                        or col == 0
                        or col == cols - 1
                    ):
                        touches_border = True

                    for dr, dc in moves:
                        new_row = row + dr
                        new_col = col + dc

                        if (
                            0 <= new_row < rows
                            and 0 <= new_col < cols
                            and board[new_row][new_col] == "O"
                            and (new_row, new_col) not in visited
                        ):
                            visited.add((new_row, new_col))
                            queue.append((new_row, new_col))

                if not touches_border:
                    for row, col in region:
                        board[row][col] = "X"