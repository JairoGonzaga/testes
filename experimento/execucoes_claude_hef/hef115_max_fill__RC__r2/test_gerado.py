import pytest
from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 — Exemplos da especificação original (docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2_docstring():
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_docstring_sem_agua():
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: soma de cada linha é 0 (math.ceil(0/capacity) == 0)
# ---------------------------------------------------------------------------

def test_r1_linha_toda_zero_contribui_zero():
    assert max_fill([[0, 0, 0, 0]], 3) == 0


def test_r1_multiplas_linhas_todas_zero():
    grid = [[0, 0], [0, 0], [0, 0]]
    assert max_fill(grid, 1) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: soma de linha exatamente igual à capacidade (divisão exata)
# ---------------------------------------------------------------------------

def test_r1_soma_igual_capacidade_uma_descida():
    assert max_fill([[1, 1, 1]], 3) == 1


def test_r1_soma_igual_capacidade_capacidade_1():
    assert max_fill([[1]], 1) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho: soma de linha um a menos que múltiplo da capacidade
# ---------------------------------------------------------------------------

def test_r1_soma_um_abaixo_do_multiplo_da_capacidade():
    # soma = 3, capacidade = 4 -> ceil(3/4) = 1
    assert max_fill([[1, 1, 1, 0]], 4) == 1


def test_r1_soma_um_acima_do_multiplo_da_capacidade():
    # soma = 5, capacidade = 4 -> ceil(5/4) = 2
    assert max_fill([[1, 1, 1, 1, 1]], 4) == 2


def test_r1_soma_um_acima_da_capacidade_capacidade_2():
    # soma = 3, capacidade = 2 -> ceil(3/2) = 2
    assert max_fill([[1, 1, 1]], 2) == 2


# ---------------------------------------------------------------------------
# R1 — Caminho: soma menor que a capacidade (arredonda para cima para 1)
# ---------------------------------------------------------------------------

def test_r1_soma_menor_que_capacidade_gera_uma_descida():
    assert max_fill([[1, 0, 0, 0]], 10) == 1


def test_r1_soma_um_menor_que_capacidade():
    assert max_fill([[1, 1, 0]], 3) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho: capacidade igual ao limite inferior (1) e superior (10)
# ---------------------------------------------------------------------------

def test_r1_capacidade_minima_1():
    grid = [[1, 1, 0, 1]]
    assert max_fill(grid, 1) == 3


def test_r1_capacidade_maxima_10():
    grid = [[1] * 10]
    assert max_fill(grid, 10) == 1


def test_r1_capacidade_10_soma_11_gera_duas_descidas():
    grid = [[1] * 11]
    assert max_fill(grid, 10) == 2


def test_r1_capacidade_10_soma_9_gera_uma_descida():
    grid = [[1] * 9]
    assert max_fill(grid, 10) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho: acumulação de múltiplas linhas (sum da lista de ceils)
# ---------------------------------------------------------------------------

def test_r1_soma_das_descidas_por_linha():
    # linhas: soma 2, soma 5, soma 0 -> ceil(2/3)=1, ceil(5/3)=2, 0
    grid = [[1, 1, 0], [1, 1, 1, 1, 1], [0, 0, 0]]
    assert max_fill(grid, 3) == 3


def test_r1_linhas_com_resto_zero_e_nao_zero():
    # ceil(4/2)=2, ceil(3/2)=2
    grid = [[1, 1, 1, 1], [1, 1, 1]]
    assert max_fill(grid, 2) == 4


# ---------------------------------------------------------------------------
# R1 — Caminho: grade de uma única linha e de uma única coluna
# ---------------------------------------------------------------------------

def test_r1_grade_uma_linha():
    assert max_fill([[0, 1, 1, 0, 1]], 2) == 2


def test_r1_grade_uma_coluna():
    grid = [[1], [0], [1], [1]]
    assert max_fill(grid, 1) == 3


def test_r1_grade_uma_celula_com_agua():
    assert max_fill([[1]], 10) == 1


def test_r1_grade_uma_celula_sem_agua():
    assert max_fill([[0]], 10) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: linhas de tamanhos maiores (limite superior de dimensão 10^2)
# ---------------------------------------------------------------------------

def test_r1_grade_100_linhas_100_colunas_preenchida():
    grid = [[1] * 100 for _ in range(100)]
    # cada linha soma 100, capacidade 1 -> 100 descidas por linha -> 10000
    assert max_fill(grid, 1) == 10000


def test_r1_grade_100_linhas_100_colunas_capacidade_10():
    grid = [[1] * 100 for _ in range(100)]
    # cada linha: ceil(100/10)=10 -> 100 linhas -> 1000
    assert max_fill(grid, 10) == 1000


def test_r1_grade_100_linhas_todas_zero():
    grid = [[0] * 100 for _ in range(100)]
    assert max_fill(grid, 7) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: tipos de entrada (valores 0/1 como booleanos e floats)
# ---------------------------------------------------------------------------

def test_r1_grid_com_booleanos_true_false():
    # True e False somam como 1 e 0 em Python
    grid = [[True, False, True]]
    assert max_fill(grid, 1) == 2


def test_r1_grid_com_inteiros_e_capacidade_float():
    # math.ceil(2/2.0) == 1
    assert max_fill([[1, 1]], 2.0) == 1


def test_r1_capacidade_float_com_resto():
    # math.ceil(3/2.0) == 2
    assert max_fill([[1, 1, 1]], 2.0) == 2


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: propagação de exceção)
# ---------------------------------------------------------------------------

def test_r1_capacidade_zero_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        max_fill([[1, 1]], 0)


def test_r1_grid_vazio_retorna_zero():
    # sum([]) == 0 -> lista vazia de ceils -> soma 0
    assert max_fill([], 3) == 0


def test_r1_linha_vazia_contribui_zero():
    assert max_fill([[]], 3) == 0


def test_r1_valor_fora_do_dominio_3_levanta_nada_e_conta_valor():
    # comportamento atual não valida 0|1: valores são somados diretamente
    assert max_fill([[3, 0]], 2) == 2


def test_r1_capacidade_negativa_produz_resultado_negativo():
    # ceil(2 / -1) == -2 -> comportamento atual sem validação
    assert max_fill([[1, 1]], -1) == -2


# ---- testes adicionais (rodada 1) ----
import math
import inspect

from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 — A docstring da função deve permanecer idêntica à especificação
# original (fixa o texto que documenta a regra de negócio)
# ---------------------------------------------------------------------------

_DOCSTRING_ESPERADA = (
    "\n    You are given a rectangular grid of wells. Each row represents a single well,\n"
    "    and each 1 in a row represents a single unit of water.\n"
    "    Each well has a corresponding bucket that can be used to extract water from it, \n"
    "    and all buckets have the same capacity.\n"
    "    Your task is to use the buckets to empty the wells.\n"
    "    Output the number of times you need to lower the buckets.\n\n"
    "    Example 1:\n"
    "        Input: \n"
    "            grid : [[0,0,1,0], [0,1,0,0], [1,1,1,1]]\n"
    "            bucket_capacity : 1\n"
    "        Output: 6\n\n"
    "    Example 2:\n"
    "        Input: \n"
    "            grid : [[0,0,1,1], [0,0,0,0], [1,1,1,1], [0,1,1,1]]\n"
    "            bucket_capacity : 2\n"
    "        Output: 5\n"
    "    \n"
    "    Example 3:\n"
    "        Input: \n"
    "            grid : [[0,0,0], [0,0,0]]\n"
    "            bucket_capacity : 5\n"
    "        Output: 0\n\n"
    "    Constraints:\n"
    "        * all wells have the same length\n"
    "        * 1 <= grid.length <= 10^2\n"
    "        * 1 <= grid[:,1].length <= 10^2\n"
    "        * grid[i][j] -> 0 | 1\n"
    "        * 1 <= capacity <= 10\n"
    "    "
)


# ---- testes adicionais (rodada 2) ----
import inspect

from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 — O texto literal da especificação deve permanecer no código-fonte.
# No código atual a string não é __doc__ (há `import math` antes dela),
# então a verificação é feita sobre o código-fonte da função.
# ---------------------------------------------------------------------------

_TRECHO_ESPECIFICACAO = (
    "    You are given a rectangular grid of wells. Each row represents a single well,\n"
    "    and each 1 in a row represents a single unit of water.\n"
    "    Each well has a corresponding bucket that can be used to extract water from it, \n"
    "    and all buckets have the same capacity.\n"
    "    Your task is to use the buckets to empty the wells.\n"
    "    Output the number of times you need to lower the buckets.\n"
)


def test_r1_fonte_contem_bloco_de_especificacao_exato():
    fonte = inspect.getsource(max_fill)
    assert _TRECHO_ESPECIFICACAO in fonte




def test_r1_fonte_contem_linha_de_especificacao_sem_prefixo():
    fonte = inspect.getsource(max_fill)
    linha = "    You are given a rectangular grid of wells. Each row represents a single well,"
    assert linha in fonte


def test_r1_fonte_nao_contem_marcador_XX_no_bloco_da_especificacao():
    fonte = inspect.getsource(max_fill)
    inicio = fonte.index("You are given a rectangular grid of wells.")
    fim = fonte.index("* 1 <= capacity <= 10")
    bloco = fonte[inicio:fim + len("* 1 <= capacity <= 10")]
    assert "XX" not in bloco


def test_r1_fonte_contem_constraint_capacity_1_a_10():
    fonte = inspect.getsource(max_fill)
    assert "* 1 <= capacity <= 10" in fonte


def test_r1_fonte_contem_exemplos_com_saidas_6_5_0():
    fonte = inspect.getsource(max_fill)
    assert "Output: 6" in fonte
    assert "Output: 5" in fonte
    assert "Output: 0" in fonte
