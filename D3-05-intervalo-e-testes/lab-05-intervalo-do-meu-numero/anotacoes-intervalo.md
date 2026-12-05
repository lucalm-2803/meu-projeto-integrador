# Anotações — Laboratório 05, o intervalo do meu número

Origem: demonstração do kit (60 casos, tabela do slide 8 do D3-E4) · semente 20260901 · nível 0.95 — o passo 5
do slide 20, registrado sem ninguém copiar nada à mão.

| variante | casos | taxa | intervalo 95% | largura |
|---|---:|---:|---|---:|
| variante_a | 60 | 0.7167 | [0.6000; 0.8333] | 0.2333 |
| variante_a (metade) | 30 | 0.6667 | [0.5000; 0.8333] | 0.3333 |
| variante_b | 60 | 0.8000 | [0.7000; 0.9000] | 0.2000 |
| variante_b (metade) | 30 | 0.7667 | [0.6000; 0.9000] | 0.3000 |

A largura com metade dos casos cresceu, para cada variante; a razão média foi ×1.46, perto de raiz de dois (1.4142) — e não perto do dobro: é o erro padrão encolhendo com a raiz de n (slide 15). A razão de CADA variante oscila em volta do valor previsto, porque percentil de reamostragem em dados de 0 e 1 anda em degraus.

## As quatro perguntas do slide 21

**1. Qual a largura do intervalo da sua métrica principal?**

R: Na demonstração, a largura da taxa da variante A é 0.2333 e da variante B é 0.2000.

**2. Os intervalos das duas variantes se sobrepõem?**

R: Sim. O intervalo da variante A é [0.6000; 0.8333] e o da variante B é [0.7000; 0.9000]; eles se sobrepõem.

**3. Com metade dos casos, quanto a largura cresceu?**

R: A largura cresceu ×1.43 na variante A e ×1.50 na variante B; a razão média foi ×1.46, perto de raiz de dois (1.4142).

**4. O que essa largura permite afirmar ao seu cliente?**

R: A demonstração estima a taxa de acerto em aproximadamente 71.67% para a variante A e 80.00% para a variante B, mas a incerteza é grande o suficiente para haver sobreposição entre os intervalos; portanto, não podemos afirmar que a variante B é superior apenas por esses intervalos. Precisamos preservar a semente e usar a comparação da diferença no laboratório seguinte antes de recomendar uma delas.
