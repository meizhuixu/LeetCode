class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        # pruning 1: length
        if len(word) > m * n:
            return False

        # pruning2: freq
        count_w = Counter(word)
        count_b = Counter(c for r in board for c in r)
        for c, freq in count_w.items():
            if freq > count_b[c]:
                return False

        # pruning3: start from less freq
        if count_b[word[0]] > count_b[word[-1]]:
            word = word[::-1]

        def dfs(x, y, idx):
            #base case
            if idx == len(word):
                return True
            if x < 0 or x >= m or y < 0 or y >= n or board[x][y] != word[idx]:
                return False

            temp = board[x][y]
            board[x][y] = '#'
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if dfs(x + dx, y + dy, idx + 1):
                    return True
            board[x][y] = temp

            return False

        for i in range(m):
            for j in range(n):
                if dfs(i, j, 0):
                    return True

        return False

        



        