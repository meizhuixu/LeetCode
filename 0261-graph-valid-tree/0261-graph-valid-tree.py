class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]

    def find(self, u):
        if self.parent[u] == u:
            return u
        self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def join(self, u, v):
        u = self.find(u)
        v = self.find(v)
        if u == v:
            return False
        self.parent[u] = v
        return True


class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        # tree: edges = n - 1; no cycle
        if len(edges) != n - 1:
            return False

        # check cycle
        uf = UnionFind(n)
        for a, b in edges:
            if not uf.join(a, b):
                return False

        return True