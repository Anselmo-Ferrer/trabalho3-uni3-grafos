# Ficha de Acompanhamento — Grupo F — UVA 10080 Gopher II

**Disciplina:** Resolução de Problemas com Grafos · **Orientador:** Prof. Me Ricardo Carubbi

**Integrantes:** Anselmo Teixeira (2410414) · João Marcelo Jucá (2410392) · Thiago Victor Ferreira (2410413)

## 1. Resumo do problema (em linguagem própria)

Temos `n` gophers e `m` buracos no plano. Um falcão chega e cada gopher tem `s` segundos para
correr (à velocidade `v`) até algum buraco. Cada buraco abriga **no máximo um** gopher. Queremos
**minimizar o número de gophers que ficam vulneráveis** (que não conseguem entrar em nenhum buraco
a tempo). A entrada tem vários casos; para cada um imprimimos a quantidade de vulneráveis.

## 2. Interpretação da entrada e da saída

- **Entrada (por caso):** linha `n m s v`; depois `n` linhas com coordenadas dos gophers; depois
  `m` linhas com coordenadas dos buracos. Vários casos até o fim do arquivo.
- Um gopher alcança um buraco se `distância <= s*v` (pois `tempo = distância/v <= s`).
- **Saída (por caso):** um inteiro = número de gophers vulneráveis = `n − (gophers salvos)`.

## 3. Modelagem da rede de fluxo

É um **emparelhamento bipartido** (gophers × buracos) reduzido a **fluxo máximo**:

```
            cap 1                 cap 1                  cap 1
   s  ───────────────►  gopher_i ──────────►  buraco_j ───────────►  t
 (origem)             (1..n)    (se alcança)  (n+1..n+m)          (sorvedouro)
```

- **Origem `s` (0):** cada unidade que sai = um gopher que será salvo.
- **Gophers (1..n):** aresta `s->gopher` cap **1** → cada gopher se salva no máximo uma vez.
- **Buracos (n+1..n+m):** aresta `gopher->buraco` cap **1**, existe só se o gopher alcança o
  buraco a tempo (compatibilidade).
- **Sorvedouro `t` (n+m+1):** aresta `buraco->t` cap **1** → cada buraco salva no máximo um gopher.

**Fluxo máximo = gophers salvos.** Resposta = `n − fluxo`.

**Por que não criamos a aresta gopher→buraco quando o gopher não alcança?** A aresta representa a
*possibilidade* daquela atribuição; sua capacidade é quantas vezes ela pode ocorrer. Se
`dist > s*v`, a atribuição é impossível → capacidade **0**. Não criar a aresta é **equivalente** a
criá-la com capacidade 0 (`0/0`): uma aresta de capacidade 0 tem capacidade residual 0 nos dois
sentidos (frente `cap−flow=0`, reversa `flow=0`), então nenhum caminho aumentante passa por ela e
ela nunca leva fluxo. Omitimos só por eficiência. Criá-la com capacidade **1** é que seria
incorreto, pois deixaria um gopher se salvar onde ele não chega.

## 4. Escolha entre Ford-Fulkerson e Edmonds-Karp

Escolhemos **Ford-Fulkerson com DFS**. Justificativa:

- as próprias instruções dizem que *"Ford-Fulkerson puro pode ser suficiente em redes pequenas ou
  com capacidades unitárias, mas pode ser lento quando o valor do fluxo é grande"* — e este é
  exatamente o caso favorável: rede **pequena** (`V ≤ 202`), capacidades **unitárias** e **fluxo
  máximo pequeno** (`≤ min(n, m) < 100`);
- como o valor do fluxo é pequeno, o número de caminhos aumentantes é no máximo `min(n, m)`, então
  o ponto fraco do Ford-Fulkerson (fluxo de valor grande) **não acontece aqui**;
- a DFS é a forma mais **direta de explicar o emparelhamento**: cada gopher procura um buraco livre
  e, se preciso, "empurra" outro gopher para outro buraco usando a aresta reversa.

Decisão validada na atividade de acompanhamento com o professor.

## 5. Instância pequena (a do enunciado)

```
2 2 5 10
1.0 1.0     (gopher G1)
2.0 2.0     (gopher G2)
100.0 100.0 (buraco H2 — o distante)
20.0 20.0   (buraco H1 — o alcançável)
```

Alcance máximo: `s*v = 5*10 = 50`, então `(s*v)² = 2500`.

Distâncias ao quadrado gopher→buraco:

| | H1 (20,20) | H2 (100,100) |
| --- | --- | --- |
| **G1 (1,1)** | (19²+19²)=722 ≤ 2500 (alcança) | (99²+99²)=19602 > 2500 (longe) |
| **G2 (2,2)** | (18²+18²)=648 ≤ 2500 (alcança) | (98²+98²)=19208 > 2500 (longe) |

Arestas de compatibilidade: `G1→H1` e `G2→H1`. (H2 está longe demais de todos.)

## 6. Execução manual passo a passo (Ford-Fulkerson com DFS)

Vértices: `s=0`, `G1=1`, `G2=2`, `H1=3` (alcançável), `H2=4` (distante), `t=5`.
Arestas: `0→1, 0→2` (cap 1); `1→3, 2→3` (cap 1); `3→5, 4→5` (cap 1). (H2=4 não recebe aresta de gopher.)

- **DFS 1:** parte de `0`, desce por `0 → 1 → 3 → 5`. Achou o sorvedouro. Gargalo = 1. Empurra 1.
  Fluxo = **1**. Residual: `0→1`, `1→3`, `3→5` ficam saturadas (cap residual 0); surgem as reversas
  `1→0, 3→1, 5→3`.
- **DFS 2:** de `0`, a aresta `0→1` está saturada, então desce por `0 → 2 → 3`. Em `3`, a saída para
  frente `3→5` está saturada; a única outra opção é a reversa `3→1`, indo para `1`; de `1`, a aresta
  `1→3` já foi usada e `1→0` só volta à origem (já visitada). A DFS **não alcança `t=5`** e volta
  atrás (backtrack) sem encontrar caminho.
- **Parada:** não existe mais caminho aumentante. **Fluxo máximo = 1.**

## 7. Verificação da resposta final

Fluxo máximo = 1 → **1 gopher salvo**. Vulneráveis = `n − fluxo = 2 − 1 = 1`.

Saída esperada: **`1`** (igual ao enunciado).

Confere com a intuição: os dois gophers só alcançam o **mesmo** buraco (H1), e o buraco abriga
apenas um. Logo um deles fica vulnerável.
