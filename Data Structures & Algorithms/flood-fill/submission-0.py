class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        startingPixel = image[sr][sc]
        if startingPixel == color:
            return image
        def recursive(r,c):
            if r < 0 or c < 0 or r >= len(image) or c >= len(image[0]):
                return 
            if image[r][c] != startingPixel:
                return
            if image[r][c] == startingPixel:
                image[r][c] = color
            recursive(r-1,c)
            recursive(r+1,c)
            recursive(r,c - 1)
            recursive(r,c + 1)
            return 

        
        image[sr][sc] = color
        recursive(sr-1,sc)
        recursive(sr+1,sc)
        recursive(sr,sc - 1)
        recursive(sr,sc + 1)
        return image
