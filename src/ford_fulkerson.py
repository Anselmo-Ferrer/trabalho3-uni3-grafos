# Fluxo maximo por Ford-Fulkerson com DFS.
# Enquanto a DFS achar um caminho de s ate t no grafo residual (so por
# arestas com residual > 0), pega o gargalo do caminho e empurra esse fluxo,
# atualizando as arestas e as reversas. Para quando nao acha mais caminho.
# Usamos DFS porque a rede e pequena e as capacidades sao unitarias, entao o
# fluxo maximo e <= min(n, m) e ha poucos caminhos aumentantes. A recursao
# desce no maximo V (<= 202) niveis, dentro do limite do Python.


class FordFulkerson:
    def __init__(self, G, s, t):
        self.value = 0
        self.marked = None
        self.edge_to = None

        # enquanto existir caminho aumentante (achado por DFS), aumenta o fluxo
        while True:
            self.marked = [False] * G.V
            self.edge_to = [None] * G.V

            if not self._dfs(G, s, t):
                break  # condicao de parada: nao ha mais caminho s -> t

            # gargalo: menor capacidade residual ao longo do caminho s -> t
            bottle = float('inf')
            v = t
            while v != s:
                bottle = min(bottle, self.edge_to[v].residual_capacity_to(v))
                v = self.edge_to[v].other(v)

            # empurra o gargalo pelo caminho, atualizando o residual
            v = t
            while v != s:
                self.edge_to[v].add_residual_flow_to(v, bottle)
                v = self.edge_to[v].other(v)

            self.value += bottle

    def _dfs(self, G, v, t):
        # DFS no grafo residual; retorna True se alcanca o sorvedouro t
        if v == t:
            return True
        self.marked[v] = True
        for e in G.adj_vertex(v):
            w = e.other(v)
            # so segue a aresta se houver capacidade residual em direcao a w
            if not self.marked[w] and e.residual_capacity_to(w) > 0:
                self.edge_to[w] = e
                if self._dfs(G, w, t):
                    return True
        return False
