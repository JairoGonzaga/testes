# Desenho 2×2 — A × AF × RS × RA × RC (claude-haiku-5-5)

149 tarefas do HumanEvalFix com todas as condições, 2235 execuções. Média por tarefa (das repetições); IC 95% por bootstrap sobre tarefas (semente 20261127).

| Métrica | A | AF | RS | RA | RC |
|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | 78.7% [73.4%–83.7%] | 85.2% [80.5%–89.7%] | 54.1% [48.3%–60.0%] | 98.7% [97.3%–99.8%] | 98.7% [97.1%–99.8%] |
| Detecção do bug humano | 95.7% [93.3%–97.8%] | 85.2% [80.5%–89.5%] | 87.2% [83.0%–91.1%] | 98.7% [97.3%–99.8%] | 98.7% [97.1%–99.8%] |
| Mutation score (metade de avaliação) | 95.8% [93.8%–97.6%] | 85.0% [80.4%–89.4%] | 87.4% [83.2%–91.2%] | 98.4% [96.9%–99.5%] | 98.5% [96.9%–99.7%] |
| Mutation score (todos os mutantes) | 95.8% [93.8%–97.7%] | 85.2% [80.5%–89.6%] | 87.4% [83.4%–91.3%] | 98.4% [96.9%–99.5%] | 98.6% [96.9%–99.7%] |
| Execuções com falso alarme | 18.2% [13.5%–23.3%] | 0.0% [0.0%–0.0%] | 37.2% [31.3%–43.6%] | 0.0% [0.0%–0.0%] | 0.0% [0.0%–0.0%] |
| Execuções utilizáveis | 96.9% [95.1%–98.4%] | 86.4% [81.7%–90.4%] | 87.2% [83.2%–91.1%] | 98.7% [97.3%–99.8%] | 98.7% [97.1%–99.8%] |
| Nº de testes | 13.4 [12.6–14.2] | 11.7 [10.8–12.6] | 25.8 [24.2–27.5] | 28.2 [27.1–29.5] | 30.3 [28.8–31.8] |

## Diferenças pareadas (por tarefa)

p de Wilcoxon (pares com diferença zero descartados); p Holm ajusta dentro de cada métrica pelas 5 comparações.

| Métrica | Comparação | Diferença [IC 95%] | p | p Holm | tarefas melhor / igual / pior |
|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | AF-A | +6.5 p.p. [+0.0 p.p. a +12.8 p.p.] | 0.0396 | 0.0793 | 43 / 79 / 27 |
| Sucesso (pega o bug, 0 falso alarme) | RS-A | -24.6 p.p. [-30.9 p.p. a -18.1 p.p.] | 3.08e-11 | 1.23e-10 | 14 / 60 / 75 |
| Sucesso (pega o bug, 0 falso alarme) | RA-RS | +44.5 p.p. [+38.7 p.p. a +50.3 p.p.] | 8.84e-20 | 4.42e-19 | 107 / 42 / 0 |
| Sucesso (pega o bug, 0 falso alarme) | RA-AF | +13.4 p.p. [+9.2 p.p. a +18.1 p.p.] | 1.4e-07 | 4.21e-07 | 38 / 109 / 2 |
| Sucesso (pega o bug, 0 falso alarme) | RC-RA | +0.0 p.p. [-1.3 p.p. a +1.3 p.p.] | 1 | 1 | 4 / 142 / 3 |
| Detecção do bug humano | AF-A | -10.5 p.p. [-14.3 p.p. a -6.9 p.p.] | 1.25e-06 | 3.75e-06 | 0 / 119 / 30 |
| Detecção do bug humano | RS-A | -8.5 p.p. [-12.8 p.p. a -4.5 p.p.] | 0.000101 | 0.000203 | 11 / 103 / 35 |
| Detecção do bug humano | RA-RS | +11.4 p.p. [+7.6 p.p. a +15.4 p.p.] | 2.62e-07 | 1.05e-06 | 33 / 116 / 0 |
| Detecção do bug humano | RA-AF | +13.4 p.p. [+9.2 p.p. a +18.1 p.p.] | 1.4e-07 | 7.02e-07 | 38 / 109 / 2 |
| Detecção do bug humano | RC-RA | +0.0 p.p. [-1.3 p.p. a +1.3 p.p.] | 1 | 1 | 4 / 142 / 3 |
| Mutation score (metade de avaliação) | AF-A | -10.8 p.p. [-14.8 p.p. a -7.0 p.p.] | 1.92e-06 | 5.77e-06 | 0 / 113 / 29 |
| Mutation score (metade de avaliação) | RS-A | -8.4 p.p. [-12.7 p.p. a -4.3 p.p.] | 0.000335 | 0.000671 | 12 / 95 / 35 |
| Mutation score (metade de avaliação) | RA-RS | +10.9 p.p. [+7.3 p.p. a +14.9 p.p.] | 5.53e-07 | 2.21e-06 | 31 / 111 / 0 |
| Mutation score (metade de avaliação) | RA-AF | +13.3 p.p. [+9.0 p.p. a +18.0 p.p.] | 1.19e-07 | 5.94e-07 | 39 / 100 / 3 |
| Mutation score (metade de avaliação) | RC-RA | +0.2 p.p. [-1.4 p.p. a +1.6 p.p.] | 0.633 | 0.633 | 7 / 130 / 5 |
| Mutation score (todos os mutantes) | AF-A | -10.6 p.p. [-14.6 p.p. a -6.9 p.p.] | 1.93e-06 | 5.78e-06 | 0 / 113 / 29 |
| Mutation score (todos os mutantes) | RS-A | -8.4 p.p. [-12.7 p.p. a -4.2 p.p.] | 0.00068 | 0.00136 | 14 / 92 / 36 |
| Mutation score (todos os mutantes) | RA-RS | +10.9 p.p. [+7.2 p.p. a +14.9 p.p.] | 5.53e-07 | 2.21e-06 | 31 / 111 / 0 |
| Mutation score (todos os mutantes) | RA-AF | +13.2 p.p. [+8.9 p.p. a +17.8 p.p.] | 5.8e-08 | 2.9e-07 | 42 / 96 / 4 |
| Mutation score (todos os mutantes) | RC-RA | +0.2 p.p. [-1.4 p.p. a +1.6 p.p.] | 0.551 | 0.551 | 8 / 130 / 4 |
| Execuções com falso alarme | AF-A | -18.8 p.p. [-23.9 p.p. a -13.8 p.p.] | 2.07e-09 | 8.28e-09 | 0 / 96 / 46 |
| Execuções com falso alarme | RS-A | +18.9 p.p. [+12.6 p.p. a +25.2 p.p.] | 1.86e-07 | 5.58e-07 | 60 / 70 / 15 |
| Execuções com falso alarme | RA-RS | -37.2 p.p. [-43.3 p.p. a -31.0 p.p.] | 5.39e-16 | 2.69e-15 | 0 / 60 / 85 |
| Execuções com falso alarme | RA-AF | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 142 / 0 |
| Execuções com falso alarme | RC-RA | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 149 / 0 |
| Execuções utilizáveis | AF-A | -10.5 p.p. [-14.5 p.p. a -6.9 p.p.] | 1.25e-06 | 3.75e-06 | 0 / 119 / 30 |
| Execuções utilizáveis | RS-A | -9.6 p.p. [-13.6 p.p. a -5.6 p.p.] | 1.42e-05 | 2.84e-05 | 9 / 104 / 36 |
| Execuções utilizáveis | RA-RS | +11.4 p.p. [+7.6 p.p. a +15.4 p.p.] | 2.62e-07 | 1.31e-06 | 33 / 116 / 0 |
| Execuções utilizáveis | RA-AF | +12.3 p.p. [+8.3 p.p. a +16.8 p.p.] | 3.23e-07 | 1.31e-06 | 36 / 111 / 2 |
| Execuções utilizáveis | RC-RA | +0.0 p.p. [-1.3 p.p. a +1.3 p.p.] | 1 | 1 | 4 / 142 / 3 |
| Nº de testes | AF-A | -1.7 [-2.3 a -1.2] | 1.61e-13 | 4.82e-13 | 0 / 77 / 72 |
| Nº de testes | RS-A | +12.5 [+10.9 a +14.0] | 1.44e-21 | 5.77e-21 | 135 / 1 / 13 |
| Nº de testes | RA-RS | +2.4 [+1.3 a +3.6] | 0.918 | 0.918 | 33 / 42 / 74 |
| Nº de testes | RA-AF | +16.6 [+15.5 a +17.7] | 3.35e-26 | 1.67e-25 | 149 / 0 / 0 |
| Nº de testes | RC-RA | +2.1 [+1.0 a +3.2] | 0.00133 | 0.00266 | 82 / 3 / 64 |

## Custo (tokens medidos × US$ 0.10 / 0.50 por 1M de entrada / saída)

| Condição | Execuções | Tokens entrada | Tokens saída | Chamadas/execução | US$ |
|---|---|---|---|---|---|
| A | 447 | 376,068 | 451,030 | 1.00 | 0.263 |
| AF | 447 | 376,068 | 451,030 | 1.00 | 0.263 |
| RS | 447 | 513,357 | 896,190 | 1.00 | 0.499 |
| RA | 447 | 513,357 | 896,190 | 1.00 | 0.499 |
| RC | 447 | 1,243,003 | 1,082,759 | 1.35 | 0.666 |
| **Total** | 2235 | 3,021,853 | 3,777,199 | | 2.191 |

## Rodadas de regressão

- RA: média 0.00 rodadas; distribuição {0: 447}
- RC: média 0.35 rodadas; distribuição {0: 365, 1: 9, 2: 73}

## Decomposição 2×2 (por tarefa)

Efeito principal = média das duas diferenças simples; interação = quanto o filtro vale a mais (ou a menos) quando o modelo vê o código. p de Wilcoxon, sem ajuste.

| Métrica | Efeito | Diferença [IC 95%] | p | tarefas melhor / igual / pior |
|---|---|---|---|---|
| Sucesso | ver o código (média de RS−A e RA−AF) | -5.6 p.p. [-9.6 p.p. a -1.6 p.p.] | 0.00882 | 34 / 51 / 64 |
| Sucesso | filtrar (média de AF−A e RA−RS) | +25.5 p.p. [+20.8 p.p. a +30.3 p.p.] | 1.86e-16 | 101 / 36 / 12 |
| Sucesso | interação ((RA−RS) − (AF−A)) | +38.0 p.p. [+30.6 p.p. a +45.9 p.p.] | 2.53e-14 | 89 / 48 / 12 |
| Detecção | ver o código (média de RS−A e RA−AF) | +2.5 p.p. [-0.6 p.p. a +5.6 p.p.] | 0.148 | 27 / 100 / 22 |
| Detecção | filtrar (média de AF−A e RA−RS) | +0.4 p.p. [-1.8 p.p. a +2.8 p.p.] | 0.457 | 21 / 109 / 19 |
| Detecção | interação ((RA−RS) − (AF−A)) | +21.9 p.p. [+16.1 p.p. a +28.4 p.p.] | 4.04e-09 | 45 / 104 / 0 |
| MS (metade de avaliação) | ver o código (média de RS−A e RA−AF) | +2.5 p.p. [-0.4 p.p. a +5.5 p.p.] | 0.14 | 28 / 93 / 21 |
| MS (metade de avaliação) | filtrar (média de AF−A e RA−RS) | +0.1 p.p. [-2.2 p.p. a +2.3 p.p.] | 0.772 | 19 / 105 / 18 |
| MS (metade de avaliação) | interação ((RA−RS) − (AF−A)) | +21.7 p.p. [+15.6 p.p. a +28.4 p.p.] | 1.35e-08 | 42 / 100 / 0 |
| Execuções com falso alarme | ver o código (média de RS−A e RA−AF) | +9.7 p.p. [+6.5 p.p. a +13.0 p.p.] | 2.64e-07 | 58 / 65 / 15 |
| Execuções com falso alarme | filtrar (média de AF−A e RA−RS) | -28.7 p.p. [-33.5 p.p. a -24.0 p.p.] | 2.72e-16 | 0 / 50 / 88 |
| Execuções com falso alarme | interação ((RA−RS) − (AF−A)) | -19.4 p.p. [-26.1 p.p. a -12.9 p.p.] | 2.64e-07 | 15 / 65 / 58 |

## RC só onde houve retorno (82 execuções em 29 tarefas)

Compara, na MESMA execução, a suíte da rodada 0 (já filtrada, igual a uma RA) com a final. Média por tarefa; p de Wilcoxon.

| Métrica | Rodada 0 | Final | Diferença [IC 95%] | p | tarefas melhor / igual / pior |
|---|---|---|---|---|---|
| Sucesso | 100.0% | 100.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 29 / 0 |
| Detecção | 100.0% | 100.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 29 / 0 |
| MS (metade de avaliação) | 99.3% | 99.8% | +0.6 p.p. [+0.0 p.p. a +1.7 p.p.] | 0.317 | 1 / 28 / 0 |
| Execuções com falso alarme | 0.0% | 0.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 29 / 0 |
| Nº de testes | 30.7 | 41.3 | +10.6 [+8.8 a +12.4] | 2.56e-06 | 29 / 0 / 0 |
