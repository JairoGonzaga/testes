# Testes de regressão gerados por LLM

Um LLM consegue escrever testes de unidade que **pegam um bug real sem dar falso alarme**?
E ajuda deixar o modelo ver o código correto (testes de regressão) em vez de só a especificação?

Experimento com tarefas do [HumanEvalFix](https://huggingface.co/datasets/bigcode/humanevalpack)
(Python: função correta, versão com bug escrito por humano, docstring e testes) e 17 funções
próprias, usando `claude-haiku-5-5` sem raciocínio.

## Condições

| Condição | O que o modelo vê | Filtro |
|---|---|---|
| **A** | só a especificação (`regras.md`) | — |
| **RA** | especificação + código correto (`referencia.py`) | testes que falham na referência são removidos |
| **RC** | igual a RA, mais até 2 rodadas de retorno com os mutantes que sobreviveram (metade "retorno" dos mutantes) | idem |

### Desenho 2×2 (separa "ver o código" de "filtrar")

|  | sem filtro | com filtro |
|---|---|---|
| **só especificação** | A | **AF** = testes de A passados pelo filtro de RA |
| **vê o código** | **RS** = 1ª resposta crua de RA | RA |

AF e RS são montados a partir das execuções já feitas (`criar_2x2.py`), sem chamada nova à API.
**RC0** = rodada 0 de RC (antes do retorno), só nas execuções em que houve retorno — mede o efeito
do retorno dentro da mesma execução.

## Métricas

Unidade de análise: a **tarefa** (média das repetições).

- **Sucesso** = execução utilizável **e** 0 falsos alarmes (nenhum teste falha na referência) **e** detecta o bug humano.
- Detecção do bug humano; falsos alarmes; execuções utilizáveis; número de testes.
- **Mutation score** na metade "avaliação" dos mutantes (a metade "retorno" é a que RC vê, por isso fica de fora).
- Custo por execução (tokens × preço do modelo).
- IC 95% por bootstrap sobre tarefas (semente 20261127); diferenças pareadas com Wilcoxon e correção de Holm.

## Estrutura

```
rodar_claude.py        roda experimento/gerar.py com a API da Anthropic
rodada_geral.py        gera e avalia em paralelo, por fatias de tarefas
criar_2x2.py           monta AF, RS e RC0 a partir de execuções existentes (sem API)
analisar_2x2.py        tabelas, testes estatísticos e gráficos
experimento/
  gerar.py             geração (condições A, RA, RC)
  executar.py          avaliação isolada de uma pasta de execuções
  verificar_gabarito.py confere que o gabarito de cada tarefa passa na referência e falha no bug
  nucleo/              prompts, condições, filtro/retorno (cenario_regressao.py), avaliação, mutantes
  funcoes/<tarefa>/    regras.md, referencia.py, defeitos/, mutantes/, gabarito.json
  tarefas_teste.json   tarefas aprovadas na triagem
  metades.json         divisão das tarefas em ajuste2 / teste2
  execucoes_claude_hef/      execuções A, RA, RC (3 repetições)
  execucoes_claude_hef_2x2/  execuções AF, RS, RC0
preparo/               scripts que montaram as tarefas a partir do HumanEvalFix
resultados/            saídas de analisar_2x2.py
benchmark/             SWT-Bench + TestGenEval adaptados ao projeto (veja benchmark/)
arquivo/               condições B/B2/B3 e versões antigas (veja arquivo/README.md)
  versao_inicial/      primeira versão do repositório (rodada com Opus, PLANO.md)
```

Cada execução fica em `<tarefa>__<condição>__r<n>/` com `meta.json` (modelo, tokens, tempo, status),
`conversa.json` (tudo o que foi enviado e recebido), `test_gerado.py` e `resultado.json` (métricas).

## Como rodar

Requisitos: Python 3 e `pip install -r requirements.txt`.

```powershell
# chave só no terminal (nunca em arquivo)
$env:ANTHROPIC_API_KEY = "<sua chave>"

# 1. testar a chave
python -X utf8 rodar_claude.py experimento x x 1 --so-testar

# 2. gerar e avaliar: 3 repetições, 8 processos
python -X utf8 rodada_geral.py experimento execucoes_claude_hef 3 8 --condicoes A,RA,RC

# 3. montar AF / RS / RC0 (sem API) e avaliá-los
python -X utf8 criar_2x2.py experimento execucoes_claude_hef execucoes_claude_hef_2x2 0 1
python -X utf8 rodada_geral.py experimento execucoes_claude_hef_2x2 x 1 --avaliar 0 1

# 4. análise
python -X utf8 analisar_2x2.py experimento resultados/2x2 execucoes_claude_hef,execucoes_claude_hef_2x2
```

Para testar a tubulação sem gastar nada: `PROVEDOR=fake` (padrão) em `experimento/gerar.py`;
a saída vai para `experimento/execucoes_fake/`. Configurações opcionais: `experimento/.env.exemplo`.

## Resultados

`claude-haiku-5-5` sem raciocínio, 149 tarefas do HumanEvalFix, 3 repetições (2235 execuções).
Média por tarefa; IC 95% por bootstrap sobre tarefas.

| Métrica | A | AF | RS | RA | RC |
|---|---|---|---|---|---|
| **Sucesso** (pega o bug, 0 falso alarme) | 78.7% [73.4–83.7] | 85.2% [80.5–89.7] | 54.1% [48.3–60.0] | **98.7%** [97.3–99.8] | **98.7%** [97.1–99.8] |
| Detecção do bug humano | 95.7% | 85.2% | 87.2% | 98.7% | 98.7% |
| Mutation score (metade de avaliação) | 95.8% | 85.0% | 87.4% | 98.4% | 98.5% |
| Execuções com falso alarme | 18.2% | 0.0% | 37.2% | 0.0% | 0.0% |
| Execuções utilizáveis | 96.9% | 86.4% | 87.2% | 98.7% | 98.7% |
| Nº de testes | 13.4 | 11.7 | 25.8 | 28.2 | 30.3 |

**Decomposição 2×2 do sucesso** (por tarefa, Wilcoxon):

- ver o código sozinho (média de RS−A e RA−AF): −5.6 p.p. [−9.6 a −1.6]. Sem filtro, ver o código **piora**:
  RS dá mais falsos alarmes que A (37.2% contra 18.2%);
- filtrar sozinho (média de AF−A e RA−RS): +25.5 p.p. [+20.8 a +30.3];
- interação: +38.0 p.p. [+30.6 a +45.9]. O filtro vale muito mais quando o modelo viu o código.
  Em A, o filtro tira os falsos alarmes mas também testes que pegariam o bug (detecção cai de 95.7% para 85.2%);
  em RA, quase nada que pega o bug é removido.

**RC × RA:** igual em sucesso (+0.0 p.p.). Nas 82 execuções (29 tarefas) em que houve retorno, a suíte
final tem 10.6 testes a mais que a rodada 0, mas sucesso e detecção já eram 100%, e o mutation score foi de
99.3% para 99.8% (p = 0.32). RC usa 1.35 chamadas por execução contra 1.00 de RA, sem ganho medido.

Na metade de teste (74 tarefas) o quadro se repete: A 77.0%, AF 84.7%, RS 49.5%, RA 97.7%, RC 98.2%.

Tabelas completas, diferenças pareadas com Holm, custo e gráficos: [`resultados/2x2/resumo.md`](resultados/2x2/resumo.md)
e [`resultados/2x2_teste2/`](resultados/2x2_teste2/).

## Dados e licença

As tarefas `hefNNN_*` vêm do **HumanEvalFix** (parte do HumanEvalPack, BigCode), licença MIT:
Muennighoff et al., *OctoPack: Instruction Tuning Code Large Language Models*, 2023.
Os mutantes, a triagem e as 17 funções próprias foram gerados neste projeto.
