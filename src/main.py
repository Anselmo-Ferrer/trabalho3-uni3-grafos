# UVA 10080 - Gopher II  (Grupo F)
#
# Modelagem como rede de fluxo (emparelhamento bipartido, cap. unitaria):
#   origem 0 -> gophers (1..n) -> buracos (n+1..n+m) -> sorvedouro (n+m+1)
#   s->gopher = 1 (cada gopher se salva 1 vez)
#   gopher->buraco = 1 (so se alcanca: dist <= s*v)
#   buraco->t = 1 (cada buraco salva 1 gopher)
# Comparamos dist ao quadrado (dx*dx + dy*dy <= (s*v)^2) pra evitar float.
# fluxo maximo = gophers salvos; resposta = n - fluxo. Algoritmo: FF com DFS.

import sys

from flow_network import FlowNetwork
from flow_edge import FlowEdge
from ford_fulkerson import FordFulkerson


def solve(n, m, s, v, gophers, holes):
    # numero de vertices: origem + n gophers + m buracos + sorvedouro
    V = n + m + 2
    source = 0
    sink = n + m + 1

    G = FlowNetwork(V)

    # origem -> cada gopher (capacidade 1)
    for i in range(n):
        G.add_edge(FlowEdge(source, 1 + i, 1))

    # cada buraco -> sorvedouro (capacidade 1)
    for j in range(m):
        G.add_edge(FlowEdge(1 + n + j, sink, 1))

    # alcance maximo ao quadrado (evita raiz quadrada e erros de float)
    limit2 = (s * v) ** 2

    # gopher -> buraco se alcanca a tempo (capacidade 1)
    for i in range(n):
        gx, gy = gophers[i]
        for j in range(m):
            hx, hy = holes[j]
            dx = gx - hx
            dy = gy - hy
            dist2 = dx * dx + dy * dy
            if dist2 <= limit2 + 1e-9:
                G.add_edge(FlowEdge(1 + i, 1 + n + j, 1))

    maxflow = FordFulkerson(G, source, sink).value

    # gophers salvos = maxflow; vulneraveis = total - salvos
    return n - int(round(maxflow))


def main():
    data = sys.stdin.read().split()
    idx = 0
    out = []

    while idx < len(data):
        # le n, m, s, v (sao inteiros)
        n = int(data[idx]); m = int(data[idx + 1])
        s = int(data[idx + 2]); v = int(data[idx + 3])
        idx += 4

        gophers = []
        for _ in range(n):
            x = float(data[idx]); y = float(data[idx + 1])
            idx += 2
            gophers.append((x, y))

        holes = []
        for _ in range(m):
            x = float(data[idx]); y = float(data[idx + 1])
            idx += 2
            holes.append((x, y))

        out.append(str(solve(n, m, s, v, gophers, holes)))

    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
