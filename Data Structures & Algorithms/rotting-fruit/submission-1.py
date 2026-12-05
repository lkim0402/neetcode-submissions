class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        # look for the rotten oranges, add coord as tuple
        q = deque([])
        rotten = 0
        fresh = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                    rotten += 1
                elif grid[r][c] == 1:
                    fresh += 1

        # per rotten orange, start bfs
        minutes = 0 # minutes
        dirs = [(0,1), (0,-1), (1,0), (-1,0)]
        while q:
            for _ in range(len(q)):
                cur_r, cur_c = q.popleft()
                # orange is rotten, lets rot its neighbors!
                for r, c in dirs:
                    dr = cur_r + r
                    dc = cur_c + c

                    # check if OOB
                    if dr < 0 or dr >= ROWS or dc < 0 or dc >= COLS:
                        continue

                    # if not OOB, check the fruit
                    if grid[dr][dc] == 1:
                        grid[dr][dc] = 2
                        fresh -= 1
                        q.append((dr, dc))

            # add minutes
            if q:
                minutes += 1
        
        return -1 if fresh > 0 else minutes