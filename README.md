# Trabalho Prático 3 — Grupo F — UVA 10080 Gopher II

**Disciplina:** Resolução de Problemas com Grafos
**Orientador:** Prof. Me Ricardo Carubbi

## Problema

- **Nome:** UVA 10080 — Gopher II
- **Link:** <https://onlinejudge.org/external/100/10080.pdf>
- **Plataforma de submissão:** <https://onlinejudge.org/>
- **Foco do grupo:** emparelhamento bipartido modelado como fluxo com capacidades unitárias.

## Integrantes do grupo

| Nome | Matrícula |
| --- | --- |
| Anselmo Teixeira | 2410414 |
| João Marcelo Jucá | 2410392 |
| Thiago Victor Ferreira | 2410413 |

## Linguagem utilizada

- **Python 3** (testado em Python 3.10).
- Nenhuma biblioteca externa. Apenas a biblioteca padrão (`sys`); a busca por caminhos
  aumentantes é uma **DFS recursiva** implementada pelo grupo.

## Como executar a solução

A solução lê da entrada padrão e escreve na saída padrão (formato exigido pelo UVA Online Judge).

```bash
cd src
python3 main.py < ../dados/entradas_do_problema.txt
```

Saída esperada para o exemplo do enunciado:

```
1
```

Para submeter no UVA, basta enviar o conteúdo de [src/main.py](src/main.py) — ele já importa
os módulos locais [src/flow_edge.py](src/flow_edge.py),
[src/flow_network.py](src/flow_network.py) e
[src/ford_fulkerson.py](src/ford_fulkerson.py).
Para uma submissão em **arquivo único** (alguns juízes exigem), há também
[src/main_single_file.py](src/main_single_file.py), que contém todo o código junto.

## Contexto do problema

Há `n` gophers (roedores) e `m` buracos, cada um numa coordenada `(x, y)`. Um falcão aparece e
cada gopher precisa chegar a algum buraco em no máximo `s` segundos, correndo à velocidade `v`.
Cada buraco protege **no máximo um** gopher. Queremos **minimizar a quantidade de gophers
vulneráveis** (os que não chegam a tempo a nenhum buraco livre).

A entrada tem **vários casos** até o fim do arquivo (EOF). Cada caso começa com `n m s v`,
seguido de `n` coordenadas de gophers e `m` coordenadas de buracos. Para cada caso, imprimimos
**um número**: a quantidade de gophers vulneráveis.

Um gopher alcança um buraco se `distância / v <= s`, ou seja, `distância <= s*v`. Para evitar
erros de ponto flutuante, comparamos **distâncias ao quadrado**:

```
dx*dx + dy*dy <= (s*v)^2
```

## Modelagem como rede de fluxo

Este é um problema de **emparelhamento bipartido máximo**: de um lado os gophers, do outro os
buracos, com uma aresta de compatibilidade quando o gopher alcança o buraco a tempo. Reduzimos
o emparelhamento a **fluxo máximo** com capacidades unitárias.

| Componente | No problema |
| --- | --- |
| **Origem `s`** (vértice `0`) | Ponto de partida; cada unidade de fluxo que sai dela representa um gopher que **será salvo**. |
| **Camada de gophers** (vértices `1..n`) | Cada gopher. |
| **Camada de buracos** (vértices `n+1..n+m`) | Cada buraco. |
| **Sorvedouro `t`** (vértice `n+m+1`) | Chegar aqui significa que **um gopher ocupou um buraco** com sucesso. |

**Arestas e capacidades:**

- `s -> gopher_i` com **capacidade 1** → cada gopher pode se salvar **no máximo uma vez**.
- `gopher_i -> buraco_j` com **capacidade 1** → só existe se o gopher `i` alcança o buraco `j`
  a tempo; representa a **compatibilidade/escolha**.
- `buraco_j -> t` com **capacidade 1** → cada buraco protege **no máximo um** gopher.

As capacidades unitárias na entrada (`s->gopher`) e na saída (`buraco->t`) são exatamente o que
garante as duas restrições do enunciado: "um gopher escolhe um buraco" e "um buraco salva um
gopher". A aresta do meio tem capacidade 1 porque cada par gopher–buraco só pode ser usado uma vez.

**Sobre as arestas que não são criadas (par inalcançável).** A aresta `gopher_i -> buraco_j`
representa a *possibilidade* de aquele gopher se salvar naquele buraco; sua capacidade é quantas
vezes essa atribuição pode acontecer. Quando `dist > s*v`, a atribuição é **impossível**, então
essa capacidade seria **0**. Não criamos a aresta nesse caso — e isso é equivalente a criá-la com
capacidade 0 (`0/0`), pois uma aresta de capacidade 0 tem **capacidade residual 0 nos dois
sentidos** (para frente `cap - flow = 0`; reversa `flow = 0`). Logo nenhum caminho aumentante
jamais passa por ela e ela nunca carrega fluxo: é inerte. Omitimos a aresta apenas por
**eficiência** (menos arestas → menos memória e busca mais rápida); criá-la com capacidade 0 não
seria *errado*, apenas inútil. O que **seria errado** é criá-la com capacidade 1, pois permitiria
um gopher "se salvar" num buraco que ele não alcança.

## Por que o valor do fluxo é a resposta

Cada unidade de fluxo percorre `s -> gopher_i -> buraco_j -> t`, o que corresponde a **um gopher
salvo** num buraco próprio. Como nenhuma aresta `s->gopher` nem `buraco->t` admite mais de uma
unidade, o fluxo máximo é exatamente o **número máximo de gophers que conseguem se salvar
simultaneamente** (emparelhamento máximo). Logo:

```
gophers vulneráveis = n - fluxo_máximo
```

## Algoritmo utilizado

Usamos **Ford-Fulkerson com DFS** (método de caminhos aumentantes usando busca em profundidade).
A cada passo:

1. **DFS no grafo residual** a partir da origem, procurando o sorvedouro, usando apenas arestas
   com **capacidade residual > 0**;
2. se há caminho, calcula o **gargalo** (menor capacidade residual do caminho);
3. **empurra** o gargalo pelo caminho, atualizando capacidades residuais das arestas e de suas
   reversas;
4. para quando **não existe mais caminho** de `s` a `t` no residual.

**Por que Ford-Fulkerson com DFS e não Edmonds-Karp (BFS)?** A escolha do algoritmo faz parte da
solução. As próprias instruções apontam que *"Ford-Fulkerson puro pode ser suficiente em redes
pequenas ou com capacidades unitárias, mas pode ser lento quando o valor do fluxo é grande"*.
Este problema é exatamente o caso favorável: a rede é **pequena** (`V ≤ 202`), as capacidades são
**unitárias** e o **valor do fluxo é pequeno** (`fluxo máximo ≤ min(n, m) < 100`). Logo, o número
de caminhos aumentantes é no máximo `min(n, m)` e o DFS encontra a solução ótima rapidamente — o
ponto fraco do Ford-Fulkerson (fluxo de valor grande) **não ocorre aqui**. O DFS também é a forma
mais natural e direta de explicar o emparelhamento bipartido (cada gopher procura um buraco e, se
preciso, "empurra" outro gopher via aresta reversa). A profundidade da recursão é limitada pelo
número de vértices (`≤ 202`), bem abaixo do limite do Python.

## Papel do grafo residual e das arestas reversas

Cada aresta `v->w` de capacidade `c` cria também, implicitamente, sua **aresta reversa** `w->v`.
A **capacidade residual** no sentido para frente é `cap - flow`; no sentido reverso é `flow`.
Empurrar fluxo por uma aresta reversa significa **desfazer** uma escolha anterior — é isso que
permite ao algoritmo recombinar pares gopher–buraco e atingir o emparelhamento máximo, e não
apenas um maximal qualquer. No código, isso está em
[src/flow_edge.py](src/flow_edge.py) (`residual_capacity_to` / `add_residual_flow_to`) e em
[src/flow_network.py](src/flow_network.py), onde a **mesma** aresta é inserida na lista de
adjacência dos dois extremos.

## Como o resultado do fluxo vira a resposta

Após o fluxo máximo, somamos as unidades que chegaram ao sorvedouro (`value` em
[src/ford_fulkerson.py](src/ford_fulkerson.py)). Esse valor é o número de gophers salvos. A resposta
do problema é `n - fluxo`. O emparelhamento em si (qual gopher foi para qual buraco) poderia ser
lido a partir das arestas `gopher_i -> buraco_j` com `flow == 1`, mas o enunciado pede apenas a
**contagem** de vulneráveis.

## Análise de complexidade

- Vértices: `V = n + m + 2`.
- Arestas: até `n + m + n·m` (no máximo `~100 + 100 + 100·100 ≈ 10.200`).
- Ford-Fulkerson com DFS: `O(E · fluxo_máximo)` no pior caso. Como o **fluxo máximo é pequeno**
  (`≤ min(n,m) < 100`), cada caso roda em `O(E · min(n,m))` — praticamente instantâneo. (O custo
  alto do Ford-Fulkerson só apareceria com fluxo de valor muito grande, o que não acontece aqui
  porque as capacidades são unitárias.)
- Memória dominada pela **lista de arestas residuais**: `O(V + E)`.

## Casos especiais tratados

- **Vários casos de teste** até EOF (leitura por tokens de toda a entrada).
- **Comparação por distância ao quadrado** (`<= (s*v)^2`) com um `epsilon` pequeno, evitando
  erro de ponto flutuante na **fronteira exata** (distância igual a `s*v` conta como alcançável).
- **Nenhum gopher salvo** (sem aresta compatível) → resposta `n`.
- **Todos salvos** → resposta `0`.
- **Mais gophers que buracos** ou vice-versa → tratado naturalmente pelas capacidades.

## Evidência de Accepted

Submissão **Accepted** no UVA Online Judge:

| Submissão | Problema | Veredito | Linguagem | Tempo | Data |
| --- | --- | --- | --- | --- | --- |
| `31174024` | 10080 — Gopher II | **Accepted** | PYTH3 | 0.210 s | 2026-06-09 14:35:03 |

O print da submissão está em [evidencias/](evidencias/) (`accepted.png`).
