# UVA 10080 - Gopher II  (Grupo F) - versao em arquivo unico (tudo junto),
# que e a que mandamos pro juiz da UVA.
#
# Modelagem (emparelhamento bipartido como fluxo, cap. unitaria):
#   origem 0 -> gophers (1..n) -> buracos (n+1..n+m) -> sorvedouro (n+m+1)
#   cap 1 em todas as arestas; gopher i liga a buraco j se dist <= s*v.
#   resposta = n - fluxo_maximo.  Algoritmo: Ford-Fulkerson com DFS.

import sys


class FlowEdge:
    def __init__(self, v, w, capacity, flow=0):
        self.v = v
        self.w = w
        self.capacity = capacity
        self.flow = flow

    def other(self, vertex):
        return self.w if vertex == self.v else self.v

    def residual_capacity_to(self, vertex):
        if vertex == self.v:
            return self.flow                 # sentido reverso
        else:
            return self.capacity - self.flow  # sentido para frente

    def add_residual_flow_to(self, vertex, delta):
        if vertex == self.v:
            self.flow -= delta
        else:
            self.flow += delta


class FlowNetwork:
    def __init__(self, V):
        self.V = V
        self.E = 0
        self.adj = [[] for _ in range(V)]

    def add_edge(self, e):
        self.adj[e.v].append(e)
        self.adj[e.w].append(e)
        self.E += 1


class FordFulkerson:
    def __init__(self, G, s, t):
        self.value = 0
        self.G = G
        while True:
            self.marked = [False] * G.V
            self.edge_to = [None] * G.V
            if not self._dfs(s, t):
                break

            bottle = float('inf')
            v = t
            while v != s:
                bottle = min(bottle, self.edge_to[v].residual_capacity_to(v))
                v = self.edge_to[v].other(v)
            v = t
            while v != s:
                self.edge_to[v].add_residual_flow_to(v, bottle)
                v = self.edge_to[v].other(v)
            self.value += bottle

    def _dfs(self, v, t):
        if v == t:
            return True
        self.marked[v] = True
        for e in self.G.adj[v]:
            w = e.other(v)
            if not self.marked[w] and e.residual_capacity_to(w) > 0:
                self.edge_to[w] = e
                if self._dfs(w, t):
                    return True
        return False


def solve(n, m, s, v, gophers, holes):
    source = 0
    sink = n + m + 1
    G = FlowNetwork(n + m + 2)

    for i in range(n):
        G.add_edge(FlowEdge(source, 1 + i, 1))
    for j in range(m):
        G.add_edge(FlowEdge(1 + n + j, sink, 1))

    limit2 = (s * v) ** 2
    for i in range(n):
        gx, gy = gophers[i]
        for j in range(m):
            hx, hy = holes[j]
            dx = gx - hx
            dy = gy - hy
            if dx * dx + dy * dy <= limit2 + 1e-9:
                G.add_edge(FlowEdge(1 + i, 1 + n + j, 1))

    return n - int(round(FordFulkerson(G, source, sink).value))


def main():
    data = sys.stdin.read().split()
    idx = 0
    out = []
    while idx < len(data):
        n = int(data[idx]); m = int(data[idx + 1])
        s = int(data[idx + 2]); v = int(data[idx + 3])
        idx += 4
        gophers = []
        for _ in range(n):
            gophers.append((float(data[idx]), float(data[idx + 1]))); idx += 2
        holes = []
        for _ in range(m):
            holes.append((float(data[idx]), float(data[idx + 1]))); idx += 2
        out.append(str(solve(n, m, s, v, gophers, holes)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
