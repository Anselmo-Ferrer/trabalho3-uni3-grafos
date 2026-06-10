# UVA 10080 — Gopher II
### Grupo F · Fluxo Máximo / Emparelhamento Bipartido

**Integrantes:** Anselmo Teixeira · João Marcelo Jucá · Thiago Victor Ferreira
**Disciplina:** Resolução de Problemas com Grafos — Prof. Me Ricardo Carubbi

> Versão em Markdown da apresentação (o arquivo visual está em `apresentacao.pdf`).
> Roteiro para até **5 minutos**.

---

## Slide 1 — Capa

- **UVA 10080 — Gopher II**
- Grupo F · Fluxo Máximo / Emparelhamento Bipartido
- Anselmo Teixeira · João Marcelo Jucá · Thiago Victor Ferreira

---

## Slide 2 — Problema / Contexto (≈1 min)

- `n` gophers e `m` buracos em coordenadas `(x, y)`
- Falcão chega → cada gopher tem `s` segundos, velocidade `v`
- Cada buraco abriga **só 1 gopher**
- Alcança o buraco se **`distância ≤ s·v`**
- **Objetivo: minimizar gophers vulneráveis**

> No exemplo: alcance `s·v = 5·10 = 50`. Os gophers G1 (1,1) e G2 (2,2) só alcançam o buraco
> **H1 (20,20)** (dist ≈ 26,9 e 25,5). O buraco **H2 (100,100)** está longe demais de todos.

---

## Slide 3 — Entrada e Saída (≈40 s)

**Entrada** (vários casos até o fim do arquivo):
```
2 2 5 10        ← n m s v
1.0 1.0         ← gopher 1
2.0 2.0         ← gopher 2
100.0 100.0     ← buraco 1
20.0 20.0       ← buraco 2
```
- `n` = nº de gophers · `m` = nº de buracos · `s` = tempo limite · `v` = velocidade

**Saída:** um único inteiro por caso = **gophers vulneráveis**
```
1
```

---

## Slide 4 — Modelagem como rede de fluxo (≈1 min)

```
        cap 1            cap 1 (se alcança)     cap 1
  s ──────────► gopher_i ───────────────► buraco_j ──────► t
origem           1..n                     n+1..n+m      sorvedouro
```

- **Origem `s`:** cada fluxo que sai = 1 gopher salvo.
- **Sorvedouro `t`:** chegar = buraco ocupado com sucesso.
- **Capacidades = 1** em todas as arestas.
- Uma unidade de fluxo `s → gopher_i → buraco_j → t` = **1 gopher salvo**.

**Par inalcançável (`dist > s·v`): a aresta não é criada.**
"Aresta ausente" = "aresta de capacidade 0 (`0/0`)" → residual 0 nos dois sentidos → nunca leva
fluxo. Omitir é só **eficiência**. O **erro** seria criá-la com capacidade **1**.

---

## Slide 5 — Algoritmo: Ford-Fulkerson com DFS (≈1 min)

- **Ford-Fulkerson com DFS** (caminhos aumentantes por busca em profundidade).
- Cada gopher procura um buraco; a **DFS** acha o caminho `s → t`.
- **Capacidade residual:** frente `cap − flow`, reversa `flow`.
- **Aresta reversa** = "empurrar" outro gopher → garante o **máximo**.
- **Para** quando a DFS não acha mais caminho `s → t`.
- **Por quê DFS?** Rede pequena + capacidades unitárias → Ford-Fulkerson é suficiente (o próprio
  enunciado diz). Fluxo máximo `≤ min(n,m)`, então o ponto fraco (fluxo grande) **não ocorre**.

> Rótulo das arestas = **fluxo/capacidade**. Rede inicial: tudo em `0/1` (fluxo 0, capacidade 1).

---

## Slide 6 — Do fluxo para a resposta (≈1 min)

- **Fluxo máximo = nº de gophers salvos** (cada unidade `s→gopher→buraco→t` = 1 salvo;
  capacidades 1 impedem contar duas vezes).
- **Resposta = `n − fluxo máximo`** (o problema pede os vulneráveis, não os salvos).
- **Exemplo:** os 2 gophers só alcançam o mesmo buraco (H1) → fluxo = 1 →
  vulneráveis = `2 − 1 = ` **`1`**

---

## Slide 7 — Complexidade e casos especiais (≈1 min)

- `V = n + m + 2` · `E ≤ n + m + n·m` (≈ 10.200 no pior caso)
- **Ford-Fulkerson/DFS:** `O(E · fluxo)`; fluxo `≤ min(n,m) < 100` → instantâneo
- **Memória:** lista de **arestas residuais** `O(V + E)`
- **Casos especiais:**
  - vários casos até o fim do arquivo;
  - fronteira exata `dist = s·v` (conta como alcançável → comparação `dx² + dy² ≤ (s·v)²`);
  - nenhum salvo → `n` · todos salvos → `0`.

---

## Slide 8 — Conclusão e resultado UVA

- Emparelhamento bipartido → **fluxo máximo** com capacidades unitárias.
- Capacidades 1 garantem: **1 gopher por buraco** e **1 buraco por gopher**.
- Algoritmo: **Ford-Fulkerson com DFS** (justificado: rede pequena + cap. unitárias).
- Resposta = **`n − fluxo máximo`**.
- **Accepted** na UVA — PYTH3 — **0.210 s** (submissão `31174024`).
