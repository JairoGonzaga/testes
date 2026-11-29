# Desenho 2×2 — A × AF × RS × RA × RC (claude-haiku-5-5, metade teste2)

74 tarefas do HumanEvalFix com todas as condições, 1110 execuções. Média por tarefa (das repetições); IC 95% por bootstrap sobre tarefas (semente 20261127).

| Métrica | A | AF | RS | RA | RC |
|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | 77.0% [68.9%–84.2%] | 84.7% [77.9%–90.5%] | 49.5% [41.4%–57.7%] | 97.7% [95.0%–99.5%] | 98.2% [95.9%–100.0%] |
| Detecção do bug humano | 95.5% [91.9%–98.2%] | 84.7% [78.4%–90.5%] | 85.1% [78.8%–91.0%] | 97.7% [95.0%–99.5%] | 98.2% [95.9%–100.0%] |
| Mutation score (metade de avaliação) | 95.7% [92.5%–98.5%] | 84.4% [77.8%–90.6%] | 85.4% [79.3%–91.1%] | 97.5% [94.8%–99.5%] | 98.0% [95.6%–99.9%] |
| Mutation score (todos os mutantes) | 95.6% [92.3%–98.4%] | 84.3% [77.8%–90.5%] | 85.4% [78.8%–91.0%] | 97.3% [94.6%–99.5%] | 98.1% [95.7%–99.9%] |
| Execuções com falso alarme | 20.0% [12.8%–27.9%] | 0.0% [0.0%–0.0%] | 40.1% [31.2%–49.3%] | 0.0% [0.0%–0.0%] | 0.0% [0.0%–0.0%] |
| Execuções utilizáveis | 96.4% [93.7%–98.6%] | 85.6% [79.3%–91.4%] | 85.1% [78.8%–91.0%] | 97.7% [95.0%–99.5%] | 98.2% [95.9%–100.0%] |
| Nº de testes | 13.4 [12.2–14.7] | 11.7 [10.5–13.0] | 25.0 [22.6–27.4] | 27.5 [25.8–29.3] | 28.8 [27.1–30.6] |

## Diferenças pareadas (por tarefa)

p de Wilcoxon (pares com diferença zero descartados); p Holm ajusta dentro de cada métrica pelas 5 comparações.

| Métrica | Comparação | Diferença [IC 95%] | p | p Holm | tarefas melhor / igual / pior |
|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | AF-A | +7.7 p.p. [-2.3 p.p. a +17.6 p.p.] | 0.148 | 0.295 | 23 / 36 / 15 |
| Sucesso (pega o bug, 0 falso alarme) | RS-A | -27.5 p.p. [-36.9 p.p. a -18.0 p.p.] | 1.42e-06 | 5.68e-06 | 7 / 24 / 43 |
| Sucesso (pega o bug, 0 falso alarme) | RA-RS | +48.2 p.p. [+39.6 p.p. a +56.8 p.p.] | 6.54e-11 | 3.27e-10 | 55 / 19 / 0 |
| Sucesso (pega o bug, 0 falso alarme) | RA-AF | +13.1 p.p. [+7.7 p.p. a +19.4 p.p.] | 0.000141 | 0.000423 | 20 / 53 / 1 |
| Sucesso (pega o bug, 0 falso alarme) | RC-RA | +0.5 p.p. [-1.4 p.p. a +2.7 p.p.] | 0.655 | 0.655 | 3 / 69 / 2 |
| Detecção do bug humano | AF-A | -10.8 p.p. [-16.7 p.p. a -5.9 p.p.] | 0.000354 | 0.00106 | 0 / 58 / 16 |
| Detecção do bug humano | RS-A | -10.4 p.p. [-17.1 p.p. a -4.1 p.p.] | 0.00282 | 0.00564 | 6 / 47 / 21 |
| Detecção do bug humano | RA-RS | +12.6 p.p. [+7.2 p.p. a +18.9 p.p.] | 0.000127 | 0.000637 | 18 / 56 / 0 |
| Detecção do bug humano | RA-AF | +13.1 p.p. [+7.7 p.p. a +19.4 p.p.] | 0.000141 | 0.000637 | 20 / 53 / 1 |
| Detecção do bug humano | RC-RA | +0.5 p.p. [-1.4 p.p. a +2.3 p.p.] | 0.655 | 0.655 | 3 / 69 / 2 |
| Mutation score (metade de avaliação) | AF-A | -11.3 p.p. [-17.4 p.p. a -6.1 p.p.] | 0.000354 | 0.00106 | 0 / 55 / 16 |
| Mutation score (metade de avaliação) | RS-A | -10.2 p.p. [-16.8 p.p. a -4.0 p.p.] | 0.00384 | 0.00767 | 6 / 45 / 20 |
| Mutation score (metade de avaliação) | RA-RS | +12.0 p.p. [+6.6 p.p. a +18.1 p.p.] | 0.000183 | 0.000825 | 17 / 54 / 0 |
| Mutation score (metade de avaliação) | RA-AF | +13.1 p.p. [+7.5 p.p. a +19.5 p.p.] | 0.000165 | 0.000825 | 20 / 50 / 1 |
| Mutation score (metade de avaliação) | RC-RA | +0.5 p.p. [-1.5 p.p. a +2.7 p.p.] | 0.667 | 0.667 | 4 / 63 / 4 |
| Mutation score (todos os mutantes) | AF-A | -11.3 p.p. [-17.4 p.p. a -6.1 p.p.] | 0.000354 | 0.00106 | 0 / 55 / 16 |
| Mutation score (todos os mutantes) | RS-A | -10.2 p.p. [-16.8 p.p. a -4.1 p.p.] | 0.00598 | 0.012 | 7 / 43 / 21 |
| Mutation score (todos os mutantes) | RA-RS | +12.0 p.p. [+6.6 p.p. a +18.1 p.p.] | 0.000183 | 0.000733 | 17 / 54 / 0 |
| Mutation score (todos os mutantes) | RA-AF | +13.0 p.p. [+7.4 p.p. a +19.2 p.p.] | 0.000115 | 0.000576 | 21 / 48 / 2 |
| Mutation score (todos os mutantes) | RC-RA | +0.7 p.p. [-1.4 p.p. a +2.8 p.p.] | 0.518 | 0.518 | 5 / 63 / 3 |
| Execuções com falso alarme | AF-A | -20.9 p.p. [-28.9 p.p. a -13.4 p.p.] | 1.49e-05 | 5.96e-05 | 0 / 47 / 24 |
| Execuções com falso alarme | RS-A | +20.0 p.p. [+10.6 p.p. a +29.6 p.p.] | 0.000484 | 0.00145 | 31 / 33 / 7 |
| Execuções com falso alarme | RA-RS | -40.1 p.p. [-49.3 p.p. a -31.2 p.p.] | 1.14e-08 | 5.68e-08 | 0 / 29 / 42 |
| Execuções com falso alarme | RA-AF | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 71 / 0 |
| Execuções com falso alarme | RC-RA | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 74 / 0 |
| Execuções utilizáveis | AF-A | -10.8 p.p. [-16.7 p.p. a -5.8 p.p.] | 0.000354 | 0.00106 | 0 / 58 / 16 |
| Execuções utilizáveis | RS-A | -11.3 p.p. [-17.6 p.p. a -5.4 p.p.] | 0.000631 | 0.00126 | 5 / 48 / 21 |
| Execuções utilizáveis | RA-RS | +12.6 p.p. [+7.2 p.p. a +18.9 p.p.] | 0.000127 | 0.000637 | 18 / 56 / 0 |
| Execuções utilizáveis | RA-AF | +12.2 p.p. [+6.8 p.p. a +18.0 p.p.] | 0.000217 | 0.000866 | 19 / 54 / 1 |
| Execuções utilizáveis | RC-RA | +0.5 p.p. [-1.4 p.p. a +2.3 p.p.] | 0.655 | 0.655 | 3 / 69 / 2 |
| Nº de testes | AF-A | -1.7 [-2.6 a -1.0] | 5.18e-08 | 1.55e-07 | 0 / 35 / 39 |
| Nº de testes | RS-A | +11.5 [+9.2 a +13.8] | 1.95e-10 | 7.8e-10 | 65 / 0 / 9 |
| Nº de testes | RA-RS | +2.6 [+1.0 a +4.4] | 0.621 | 0.621 | 18 / 19 / 37 |
| Nº de testes | RA-AF | +15.8 [+14.4 a +17.4] | 7.7e-14 | 3.85e-13 | 74 / 0 / 0 |
| Nº de testes | RC-RA | +1.3 [+0.0 a +2.6] | 0.109 | 0.218 | 39 / 1 / 34 |

## Custo (tokens medidos × US$ 0.10 / 0.50 por 1M de entrada / saída)

| Condição | Execuções | Tokens entrada | Tokens saída | Chamadas/execução | US$ |
|---|---|---|---|---|---|
| A | 222 | 187,470 | 228,410 | 1.00 | 0.133 |
| AF | 222 | 187,470 | 228,410 | 1.00 | 0.133 |
| RS | 222 | 256,551 | 451,158 | 1.00 | 0.251 |
| RA | 222 | 256,551 | 451,158 | 1.00 | 0.251 |
| RC | 222 | 527,833 | 526,094 | 1.26 | 0.316 |
| **Total** | 1110 | 1,415,875 | 1,885,230 | | 1.084 |

## Rodadas de regressão

- RA: média 0.00 rodadas; distribuição {0: 222}
- RC: média 0.26 rodadas; distribuição {0: 191, 1: 5, 2: 26}

## Decomposição 2×2 (por tarefa)

Efeito principal = média das duas diferenças simples; interação = quanto o filtro vale a mais (ou a menos) quando o modelo vê o código. p de Wilcoxon, sem ajuste.

| Métrica | Efeito | Diferença [IC 95%] | p | tarefas melhor / igual / pior |
|---|---|---|---|---|
| Sucesso | ver o código (média de RS−A e RA−AF) | -7.2 p.p. [-12.8 p.p. a -1.6 p.p.] | 0.0244 | 16 / 21 / 37 |
| Sucesso | filtrar (média de AF−A e RA−RS) | +27.9 p.p. [+20.7 p.p. a +35.4 p.p.] | 5.11e-09 | 52 / 15 / 7 |
| Sucesso | interação ((RA−RS) − (AF−A)) | +40.5 p.p. [+29.3 p.p. a +51.8 p.p.] | 5.22e-08 | 48 / 20 / 6 |
| Detecção | ver o código (média de RS−A e RA−AF) | +1.4 p.p. [-2.9 p.p. a +5.6 p.p.] | 0.529 | 13 / 47 / 14 |
| Detecção | filtrar (média de AF−A e RA−RS) | +0.9 p.p. [-2.5 p.p. a +4.3 p.p.] | 0.47 | 12 / 53 / 9 |
| Detecção | interação ((RA−RS) − (AF−A)) | +23.4 p.p. [+14.9 p.p. a +32.9 p.p.] | 1.62e-05 | 24 / 50 / 0 |
| MS (metade de avaliação) | ver o código (média de RS−A e RA−AF) | +1.4 p.p. [-2.6 p.p. a +5.6 p.p.] | 0.406 | 13 / 45 / 13 |
| MS (metade de avaliação) | filtrar (média de AF−A e RA−RS) | +0.4 p.p. [-2.9 p.p. a +3.8 p.p.] | 0.763 | 11 / 51 / 9 |
| MS (metade de avaliação) | interação ((RA−RS) − (AF−A)) | +23.3 p.p. [+14.6 p.p. a +32.8 p.p.] | 2.45e-05 | 23 / 48 / 0 |
| Execuções com falso alarme | ver o código (média de RS−A e RA−AF) | +10.4 p.p. [+5.5 p.p. a +15.4 p.p.] | 0.000484 | 31 / 30 / 7 |
| Execuções com falso alarme | filtrar (média de AF−A e RA−RS) | -31.5 p.p. [-38.6 p.p. a -24.5 p.p.] | 6.57e-09 | 0 / 24 / 44 |
| Execuções com falso alarme | interação ((RA−RS) − (AF−A)) | -20.8 p.p. [-30.4 p.p. a -11.0 p.p.] | 0.000484 | 7 / 30 / 31 |

## RC só onde houve retorno (31 execuções em 12 tarefas)

Compara, na MESMA execução, a suíte da rodada 0 (já filtrada, igual a uma RA) com a final. Média por tarefa; p de Wilcoxon.

| Métrica | Rodada 0 | Final | Diferença [IC 95%] | p | tarefas melhor / igual / pior |
|---|---|---|---|---|---|
| Sucesso | 100.0% | 100.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 12 / 0 |
| Detecção | 100.0% | 100.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 12 / 0 |
| MS (metade de avaliação) | 99.6% | 99.6% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 12 / 0 |
| Execuções com falso alarme | 0.0% | 0.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 12 / 0 |
| Nº de testes | 29.7 | 40.6 | +10.9 [+8.5 a +13.5] | 0.000488 | 12 / 0 / 0 |
