# Aresta da rede de fluxo. Guarda capacidade e fluxo atual.
# A capacidade residual e (cap - flow) para frente e (flow) no sentido
# reverso - a reversa e o que deixa a gente desfazer uma escolha depois.
# Baseada na ideia da FlowEdge da base algs4.


class FlowEdge:
    def __init__(self, v, w, capacity, flow=0):
        self.v = v                 # vertice de origem (tail)
        self.w = w                 # vertice de destino (head)
        self.capacity = capacity   # capacidade da aresta
        self.flow = flow           # fluxo atual na aresta

    def From(self):
        return self.v

    def To(self):
        return self.w

    def other(self, vertex):
        # retorna o outro extremo da aresta
        if vertex == self.v:
            return self.w
        elif vertex == self.w:
            return self.v
        else:
            raise Exception("vertice invalido na aresta")

    def residual_capacity_to(self, vertex):
        # capacidade residual disponivel em direcao a 'vertex'
        if vertex == self.v:        # sentido reverso (desfazer fluxo)
            return self.flow
        elif vertex == self.w:      # sentido para frente
            return self.capacity - self.flow
        else:
            raise Exception("vertice invalido na aresta")

    def add_residual_flow_to(self, vertex, delta):
        # empurra 'delta' de fluxo em direcao a 'vertex'
        if vertex == self.v:        # diminui o fluxo (usa aresta reversa)
            self.flow -= delta
        elif vertex == self.w:      # aumenta o fluxo (sentido para frente)
            self.flow += delta
        else:
            raise Exception("vertice invalido na aresta")

    def __str__(self):
        return "%d->%d %d/%d" % (self.v, self.w, self.flow, self.capacity)
