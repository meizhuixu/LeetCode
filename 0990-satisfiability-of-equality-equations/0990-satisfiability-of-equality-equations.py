class UnionFind:
    def __init__(self):
        self.parent = [i for i in range(26)]

    def find(self, u):
        if u == self.parent[u]:
            return u
        self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def is_same(self, u, v):
        u = self.find(u)
        v = self.find(v)
        return u == v

    def join(self, u, v):
        u = self.find(u)
        v = self.find(v)
        if u != v:
            self.parent[u] = v
        return


class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        equal = []
        unequal = []
        for e in equations:
            if e[1] == '=':
                equal.append((ord(e[0]) - ord('a'), ord(e[-1]) - ord('a')))
            else:
                unequal.append((ord(e[0]) - ord('a'), ord(e[-1]) - ord('a')))

        uf = UnionFind()
        for a, b in equal:
            uf.join(a, b)

        for c, d in unequal:
            if uf.is_same(c, d):
                return False

        return True
        