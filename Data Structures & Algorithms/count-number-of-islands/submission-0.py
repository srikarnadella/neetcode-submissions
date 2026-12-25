class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def recursive(r,c):
            RBOUNDS = len(grid) - 1
            CBOUNDS = len(grid[0]) - 1
            if r < 0 or r > RBOUNDS or c < 0 or c > CBOUNDS:
                return
            if grid[r][c] == "0":
                return

            grid[r][c] = "0"
            recursive(r,c+1)
            recursive(r,c-1)
            recursive(r+1,c)
            recursive(r-1,c)
        
        count = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    count+=1
                    recursive(r,c)
                    
        return count

        