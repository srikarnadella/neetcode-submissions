class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        time, count = 0 , 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 2:
                    q.append([r,c])
                elif grid[r][c] == 1:
                    count+=1
                else:
                    continue

        DIRECTIONS = [[1,0], [-1,0], [0,1], [0,-1]]

        while q and count > 0:
            temp = len(q)
            for i in range(temp):
                r,c = q.popleft()
                for dr, dc in DIRECTIONS:
                    newR, newC = dr + r, dc + c
                    if newC in range(len(grid[0])) and newR in range(len(grid)) and grid[newR][newC] == 1:
                        grid[newR][newC] = 2
                        count-=1
                        q.append([newR, newC])
            time +=1
        return time if count == 0 else -1
        