class UnionFind:
    def __init__(self):
        self.parent = list(range(26))

    def find(self, u):
        if u == self.parent[u]:
            return u
        self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def is_same(self, u, v):
        return self.find(u) == self.find(v)

    def join(self, u, v):
        u = self.find(u)
        v = self.find(v)
        if u != v:
            self.parent[u] = v


class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        uf = UnionFind()

        for e in equations:
            if e[1] == '=':
                uf.join(ord(e[0]) - ord('a'), ord(e[-1]) - ord('a'))


        for e in equations:
            if e[1] == '!' and uf.is_same(ord(e[0]) - ord('a'), ord(e[-1]) - ord('a')):
                return False

        return True
        