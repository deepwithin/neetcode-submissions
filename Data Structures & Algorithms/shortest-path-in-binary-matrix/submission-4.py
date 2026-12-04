from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        directions = [[1,1], [1,0], [0,1], [-1,1], [1,-1], [0,-1], [-1,0], [-1,-1]]
        q = deque()
        ROWS = len(grid)
        COLS = len(grid[0])
        dist = 1
        min_dist = ROWS*COLS

        if grid[0][0] == 0:
            q.append([0,0])
            grid[0][0] = 1 # don't consider again
        else:
            return -1

        while q:
            length_of_wave = len(q)

            for i in range(length_of_wave):
                row, col = q.popleft()

                if row == ROWS - 1 and col == COLS - 1:
                    # we found the n-1, n-1 cell
                    return dist

                for dr, dc in directions:
                    new_r = row + dr
                    new_c = col + dc
                    if 0 <= new_r < ROWS and 0 <= new_c < COLS:
                        if grid[new_r][new_c] == 0:
                            q.append([new_r, new_c])
                            grid[new_r][new_c] = 1 # don't consider again

            dist += 1

        return -1


