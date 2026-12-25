class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
            def recursive(r,c):
                RBOUND, CBOUND = len(grid), len(grid[0])

                if r < 0 or r >= RBOUND or c < 0 or c >= CBOUND:
                    return 0
                if grid[r][c] == 0:
                    return 0
                grid[r][c] = 0
                
                return 1 + recursive(r+1, c) + recursive(r-1, c) + recursive(r, c + 1) + recursive(r, c-1)

            

            count = 0

            for r in range(len(grid)):
                for c in range(len(grid[0])):
                    if grid[r][c] == 1:
                        output = recursive(r,c)

                        count = max(output, count)
            return count