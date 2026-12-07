from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [[1,0], [0,1], [-1,0], [0,-1]]
        fresh = 0
        rotten = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    rotten.append((r,c))

        # print(fresh)
        # print(rotten)

        time = 0
        while rotten:
            length = len(rotten)
            if fresh == 0:
                break
            for i in range(length):
                row, col = rotten.popleft()

                # check the neighbors
                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc

                    if (0 <= nr < ROWS and 0 <= nc < COLS and 
                        grid[nr][nc] == 1):
                        grid[nr][nc] = 2
                        fresh -= 1
                        rotten.append((nr, nc))

            print(rotten)
            time += 1
            print(time)

        if fresh == 0:
            return time
        else:
            return -1





