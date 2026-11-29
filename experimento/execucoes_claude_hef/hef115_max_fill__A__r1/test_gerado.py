import math

import pytest

from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 — Comportamento descrito na docstring (exemplos oficiais)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_capacidade_1():
    # Exemplo 1 da especificação: 1 + 2 + 4 + ... total de unidades = 6, capacidade 1
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2_capacidade_2():
    # Exemplo 2 da especificação: capacidade 2, resultado 5
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_grade_sem_agua():
    # Exemplo 3 da especificação: nenhum poço com água -> 0 descidas
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# ---------------------------------------------------------------------------
# R1 — Cada linha é um poço; cada balde extrai até `capacity` unidades por descida
# (decorre diretamente da descrição do problema)
# ---------------------------------------------------------------------------

def test_r1_cada_linha_e_um_poco_independente():
    # Duas linhas com 1 unidade cada, capacidade 1 -> 2 descidas (um balde por poço)
    grid = [[1, 0], [0, 1]]
    assert max_fill(grid, 1) == 2


def test_r1_balde_nao_e_compartilhado_entre_poços():
    # Poço com 3 unidades e poço com 1 unidade, capacidade 2:
    # poço 1 precisa de ceil(3/2)=2 descidas, poço 2 precisa de 1 -> total 3
    grid = [[1, 1, 1], [1, 0, 0]]
    assert max_fill(grid, 2) == 3


def test_r1_capacidade_maior_que_agua_do_poco_conta_uma_descida():
    # Poço com 2 unidades e capacidade 10 -> uma única descida
    grid = [[1, 1, 0, 0]]
    assert max_fill(grid, 10) == 1


# ---------------------------------------------------------------------------
# R1 — Valores-limite de capacidade (1 <= capacity <= 10)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_capacidade_1_uma_descida_por_unidade():
    # Com capacidade 1, cada unidade exige uma descida
    grid = [[1, 1, 1, 1]]
    assert max_fill(grid, 1) == 4


def test_r1_limite_superior_capacidade_10():
    # Poço com 10 unidades e capacidade 10 -> uma descida
    grid = [[1] * 10]
    assert max_fill(grid, 10) == 1


def test_r1_limite_superior_capacidade_10_com_excesso():
    # Poço com 11 unidades e capacidade 10 -> ceil(11/10) = 2 descidas
    grid = [[1] * 11]
    assert max_fill(grid, 10) == 2


# ---------------------------------------------------------------------------
# R1 — Valores-limite de dimensões (1 <= grid.length <= 10^2)
# ---------------------------------------------------------------------------

def test_r1_limite_grade_uma_linha_uma_coluna_com_agua():
    grid = [[1]]
    assert max_fill(grid, 1) == 1


def test_r1_limite_grade_uma_linha_uma_coluna_sem_agua():
    grid = [[0]]
    assert max_fill(grid, 1) == 0


def test_r1_limite_grade_maxima_100_linhas_todas_com_agua():
    # 100 poços, cada um com 100 unidades (colunas no limite 10^2), capacidade 1
    grid = [[1] * 100 for _ in range(100)]
    assert max_fill(grid, 1) == 100 * 100


def test_r1_limite_grade_maxima_sem_agua():
    grid = [[0] * 100 for _ in range(100)]
    assert max_fill(grid, 10) == 0


# ---------------------------------------------------------------------------
# R1 — Cálculo por poço: ceil(unidades_no_poço / capacity)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "unidades, capacidade, esperado",
    [
        (1, 1, 1),
        (2, 1, 2),
        (5, 2, 3),
        (7, 3, 3),
        (9, 10, 1),
        (10, 10, 1),
        (11, 10, 2),
        (20, 7, 3),
    ],
)
def test_r1_numero_de_descidas_por_poco_e_teto_da_divisao(unidades, capacidade, esperado):
    grid = [[1] * unidades]
    assert max_fill(grid, capacidade) == esperado
    assert max_fill(grid, capacidade) == math.ceil(unidades / capacidade)


# ---------------------------------------------------------------------------
# R1 — Soma das descidas de todos os poços
# ---------------------------------------------------------------------------

def test_r1_soma_das_descidas_de_todos_os_pocos():
    # Poços com 4, 3 e 0 unidades; capacidade 2 -> 2 + 2 + 0 = 4
    grid = [[1, 1, 1, 1], [1, 1, 1, 0], [0, 0, 0, 0]]
    assert max_fill(grid, 2) == 4
