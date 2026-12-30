class UnionFind:
    def __init__(self, n):
        # self.parent[i] is the parent of i
        self.parent = [i for i in range(n + 1)]

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def join(self, u, v):
        u = self.find(u)
        v = self.find(v)
        if u != v:
            self.parent[u] = v
        return

    def is_connected(self, u, v):
        u = self.find(u)
        v = self.find(v)
        return u == v
        

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        uf = UnionFind(n)

        for u, v in edges:
            if uf.is_connected(u, v):
                return [u, v]
            uf.join(u, v)

        return

        