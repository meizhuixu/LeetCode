class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m, n = len(board), len(board[0])
        def dfs(x, y, old, new):
            if x < 0 or x >= m or y < 0 or y >= n or board[x][y] != old:
                return

            board[x][y] = new
            dfs(x + 1, y, old, new)
            dfs(x - 1, y, old, new)
            dfs(x, y + 1, old, new)
            dfs(x, y - 1, old, new)
            return

        # turn edge 'O' into 'Y'
        for i in range(m):
            dfs(i, 0, 'O', 'Y')
            dfs(i, n - 1, 'O', 'Y')
        for j in range(n):
            dfs(0, j, 'O', 'Y')
            dfs(m - 1, j, 'O', 'Y')

        # turn surrounded 'O' into 'X'
        for i in range(m):
            for j in range(n):
                dfs(i, j, 'O', 'X')

        # turn edge 'Y' back to 'O'
        for i in range(m):
            dfs(i, 0, 'Y', 'O')
            dfs(i, n - 1, 'Y', 'O')
        for j in range(n):
            dfs(0, j, 'Y', 'O')
            dfs(m - 1, j, 'Y', 'O')

        return


        
