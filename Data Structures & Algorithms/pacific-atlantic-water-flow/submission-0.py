from collections import deque
class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights or not heights[0]:
            return []

        pc = deque()
        at = deque()
        visited_p = set()
        visited_a = set()
        nr = len(heights)
        nc = len(heights[0])
        h = heights
        ans = []

        pc.append((0, nc-1))
        visited_p.add((0, nc-1))
        at.append((0, nc-1))
        visited_a.add((0, nc-1))
        pc.append((nr-1, 0))
        visited_p.add((nr-1, 0))
        at.append((nr-1, 0))
        visited_a.add((nr-1, 0))

        for r in range(nr):
            for c in range(nc):
                if (r, c) == (0, nc - 1) or (r, c) == (nr-1, 0):
                    continue
                
                if r == 0 or c == 0:
                    pc.append([r, c])
                    visited_p.add((r, c))

                if r == nr - 1 or c == nc - 1:
                    at.append([r, c])
                    visited_a.add((r, c))

        moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        def check(queue, visited):
            while queue:
                r, c = queue.popleft()

                for ar, ac in moves:
                    new_r, new_c = ar + r, ac + c
                    
                    if (new_r, new_c) in visited:
                        continue
                    
                    if 0 <= new_r < nr and 0 <= new_c < nc and h[new_r][new_c] >= h[r][c]:
                        queue.append((new_r, new_c))
                        visited.add((new_r, new_c))

        check(at, visited_a)
        check(pc, visited_p)

        return list(visited_a.intersection(visited_p))

            