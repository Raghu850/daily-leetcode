class Solution:
    def countNegatives(self, grid: List[List[int]]) -> int:
        rows=len(grid)
        col=len(grid[0])
        count=0
        r,c=0,col-1
        while r<rows and c>=0:
            if grid[r][c]<0:
                count+=(rows-r)
                c-=1
            else:
                r+=1
        return count