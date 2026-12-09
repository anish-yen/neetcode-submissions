from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        #bfs- shortest
        #start from treasures outwards - if land
        #edge case
        #water stays same, 0
        #edge case 1x1
        #inf

        visited = set()


        q = deque()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                
                if grid[i][j] == 0:
                    q.append((i,j, 0)) #include distance as well mark land
                elif grid[i][j] == -1:
                    continue
                
        #after find all treasure chests:
        #start bfs
        #set distance to pop.dstance plus 1
        while q:
            i,j,d = q.popleft()
            
            for nr, nc in [(i, j+1),(i, j-1),(i+1, j), (i-1, j)]:
                if 0<=nr<len(grid) and 0<=nc<len(grid[0]):
                    if grid[nr][nc] == 2147483647:
                        q.append((nr, nc, d+1)) #dont need visited sets so if land cell not infinited anymore-basically visited
                        grid[nr][nc] = d+1
                    

        
                # else:
                #     q.append(i, j, )
                #     visited.add(i,j)
                #     grid[i][]
