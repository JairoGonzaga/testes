import pytest
from alvo import max_fill


# R1 — Exemplos da docstring

def test_r1_exemplo_1():
    # Exemplo 1: 1 unidade por balde, 5 unidades de água no total -> 6 baldadas
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2():
    # Exemplo 2: capacidade 2, 12 unidades no total -> 5 baldadas
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_grade_sem_agua():
    # Exemplo 3: nenhuma unidade de água -> 0 baldadas
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# R1 — Interpretação: cada poço (linha) é esvaziado independentemente,
# e o número de baldadas por poço é ceil(unidades / capacidade).

def test_r1_capacidade_um_conta_cada_unidade():
    grid = [[1, 1, 1]]
    assert max_fill(grid, 1) == 3


def test_r1_capacidade_igual_a_quantidade_em_um_balde():
    grid = [[1, 1, 1, 1]]
    assert max_fill(grid, 4) == 1


def test_r1_capacidade_maior_que_quantidade_em_um_balde():
    grid = [[1, 1]]
    assert max_fill(grid, 10) == 1


def test_r1_arredondamento_para_cima_por_poco():
    # 5 unidades com capacidade 2 -> ceil(5/2) = 3
    grid = [[1, 1, 1, 1, 1]]
    assert max_fill(grid, 2) == 3


def test_r1_soma_entre_poços_independentes():
    # Poço 1: 3 unidades, cap 2 -> 2 baldadas
    # Poço 2: 1 unidade,  cap 2 -> 1 baldada
    grid = [[1, 1, 1], [1, 0, 0]]
    assert max_fill(grid, 2) == 3


# R1 — Fronteiras de dimensão e capacidade

def test_r1_grade_minima_uma_celula_vazia():
    # 1 <= grid.length e 1 <= comprimento da linha
    assert max_fill([[0]], 1) == 0


def test_r1_grade_minima_uma_celula_cheia():
    assert max_fill([[1]], 1) == 1


def test_r1_capacidade_minima_um():
    grid = [[1, 0, 1], [1, 1, 1]]
    assert max_fill(grid, 1) == 5


def test_r1_capacidade_maxima_dez():
    # 10 unidades com capacidade 10 -> 1 baldada
    grid = [[1] * 10]
    assert max_fill(grid, 10) == 1


def test_r1_capacidade_maxima_com_excedente():
    # 11 unidades com capacidade 10 -> 2 baldadas
    grid = [[1] * 10, [1]]
    assert max_fill(grid, 10) == 2


def test_r1_grade_maxima_100_linhas_100_colunas_vazia():
    grid = [[0] * 100 for _ in range(100)]
    assert max_fill(grid, 1) == 0


def test_r1_grade_maxima_100_linhas_100_colunas_cheia_capacidade_um():
    # 10000 unidades, capacidade 1 -> 10000 baldadas
    grid = [[1] * 100 for _ in range(100)]
    assert max_fill(grid, 1) == 10000


def test_r1_grade_maxima_100_linhas_100_colunas_cheia_capacidade_dez():
    # Cada poço: 100 unidades, capacidade 10 -> 10 baldadas por poço
    grid = [[1] * 100 for _ in range(100)]
    assert max_fill(grid, 10) == 1000


# R1 — Casos de borda do conteúdo da grade

def test_r1_todos_os_poços_cheios_mesma_capacidade():
    grid = [[1, 1], [1, 1]]
    assert max_fill(grid, 2) == 2


def test_r1_um_unico_poco_com_uma_unidade_restante():
    grid = [[1, 1, 1, 1, 1, 1, 1]]
    assert max_fill(grid, 3) == 3
