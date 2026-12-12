class Solution:
    def rotateGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        m, n = len(grid), len(grid[0])
        layers = min(m, n) // 2
        
        for layer in range(layers):
            elements = []
            
            top, left = layer, layer
            bottom, right = m - 1 - layer, n - 1 - layer
            
            # 1. Extract elements counter-clockwise
            # Top row
            for j in range(left, right):
                elements.append(grid[top][j])
            # Right column
            for i in range(top, bottom):
                elements.append(grid[i][right])
            # Bottom row
            for j in range(right, left, -1):
                elements.append(grid[bottom][j])
            # Left column
            for i in range(bottom, top, -1):
                elements.append(grid[i][left])
                
            # 2. Rotate counter-clockwise by effective k
            L = len(elements)
            rot_k = k % L
            rotated = elements[rot_k:] + elements[:rot_k]
            
            # 3. Put rotated elements back into grid
            idx = 0
            # Top row
            for j in range(left, right):
                grid[top][j] = rotated[idx]
                idx += 1
            # Right column
            for i in range(top, bottom):
                grid[i][right] = rotated[idx]
                idx += 1
            # Bottom row
            for j in range(right, left, -1):
                grid[bottom][j] = rotated[idx]
                idx += 1
            # Left column
            for i in range(bottom, top, -1):
                grid[i][left] = rotated[idx]
                idx += 1

        return grid