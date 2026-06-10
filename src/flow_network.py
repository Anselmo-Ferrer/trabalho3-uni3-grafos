# Rede de fluxo em lista de adjacencia. A mesma aresta entra na lista dos
# dois vertices que ela liga: assim ela serve de aresta "para frente" para
# um e de "reversa" para o outro, e o grafo residual se mantem sozinho.
# Baseada na FlowNetwork da base algs4.


class FlowNetwork:
    def __init__(self, V):
        self.V = V                              # numero de vertices
        self.E = 0                              # numero de arestas
        self.adj = [[] for _ in range(V)]       # lista de adjacencia

    def add_edge(self, e):
        v = e.From()
        w = e.To()
        self.adj[v].append(e)   # aresta para frente fica na lista de v
        self.adj[w].append(e)   # mesma aresta serve de reversa na lista de w
        self.E += 1

    def adj_vertex(self, v):
        return self.adj[v]

    def __str__(self):
        s = "%d vertices, %d arestas\n" % (self.V, self.E)
        for v in range(self.V):
            adjs = "  ".join(str(e) for e in self.adj[v])
            s += "%d: %s\n" % (v, adjs)
        return s
