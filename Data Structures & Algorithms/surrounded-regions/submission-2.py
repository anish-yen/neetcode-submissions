import sys
sys.setrecursionlimit(20000)
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        #crawl connected zeros
        #if touches boundary leave alone
        #if region touches nonborder cell- x
        #if region n3ever touches outer border- flip to x, if not leave all


        
        visited = set()
        valid= True
        region = []
        def dfs(i, j):
            nonlocal valid
            if (i,j) in visited or i >= len(board) or j >= len(board[0]) or j< 0 or i < 0 or board[i][j]=="X":
                return
            
            visited.add((i,j))
            region.append((i,j))
            
            if i == 0 or i == len(board) -1 or j == 0 or j == len(board[0])-1:
                valid = False
            
            dfs(i+1, j)
            dfs(i-1, j)
            dfs(i, j-1)
            dfs(i, j+1)
            return valid
        

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == "O" and (i,j) not in visited:
                    region =[]
                    valid = True
                    dfs(i,j)
                    if valid:
                        for r,c in region:
                            board[r][c] ="X"
            #valid = True