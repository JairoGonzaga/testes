import math
import pytest

from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2_docstring():
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_docstring_grid_vazio_de_agua():
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# ---------------------------------------------------------------------------
# R1 — Caminhos de cálculo: math.ceil(sum(linha) / capacity) somado por linha
# ---------------------------------------------------------------------------

def test_r1_linha_com_soma_zero_contribui_zero():
    assert max_fill([[0, 0, 0, 0]], 3) == 0


def test_r1_linha_com_soma_exatamente_igual_capacidade_contribui_1():
    # sum == capacity -> ceil(1.0) == 1
    assert max_fill([[1, 1, 1]], 3) == 1


def test_r1_linha_com_soma_um_abaixo_da_capacidade_contribui_1():
    # sum = capacity - 1 -> ceil(fração < 1) == 1
    assert max_fill([[1, 1, 0]], 3) == 1


def test_r1_linha_com_soma_um_acima_da_capacidade_contribui_2():
    # sum = capacity + 1 -> ceil(>1) == 2
    assert max_fill([[1, 1, 1, 1]], 3) == 2


def test_r1_linha_com_soma_duas_vezes_capacidade_contribui_2():
    assert max_fill([[1, 1, 1, 1, 1, 1]], 3) == 2


def test_r1_linha_com_soma_duas_vezes_capacidade_mais_um_contribui_3():
    assert max_fill([[1, 1, 1, 1, 1, 1, 1]], 3) == 3


def test_r1_capacidade_um_conta_cada_unidade():
    grid = [[1, 1, 1], [1, 0, 1]]
    assert max_fill(grid, 1) == 5


def test_r1_capacidade_maxima_10_linha_cheia():
    grid = [[1] * 10]
    assert max_fill(grid, 10) == 1


def test_r1_capacidade_maxima_10_linha_com_11_unidades():
    grid = [[1] * 11]
    assert max_fill(grid, 10) == 2


def test_r1_capacidade_maxima_10_linha_com_20_unidades():
    grid = [[1] * 20]
    assert max_fill(grid, 10) == 2


def test_r1_capacidade_maxima_10_linha_com_21_unidades():
    grid = [[1] * 21]
    assert max_fill(grid, 10) == 3


def test_r1_soma_de_varias_linhas_e_independente_entre_linhas():
    # Cada linha é arredondada separadamente, não o total
    grid = [[1], [1], [1]]  # cada linha ceil(1/2) = 1
    assert max_fill(grid, 2) == 3


def test_r1_linhas_vazias_e_cheias_misturadas():
    grid = [[0, 0], [1, 1], [0, 0], [1, 0]]
    # 0 + ceil(2/2) + 0 + ceil(1/2) = 0 + 1 + 0 + 1
    assert max_fill(grid, 2) == 2


def test_r1_uma_unica_linha_com_uma_unidade():
    assert max_fill([[1]], 1) == 1


def test_r1_uma_unica_linha_zero():
    assert max_fill([[0]], 1) == 0


def test_r1_grid_1x1_com_capacidade_maxima():
    assert max_fill([[1]], 10) == 1


def test_r1_grid_1x1_vazio_com_capacidade_maxima():
    assert max_fill([[0]], 10) == 0


def test_r1_grid_100_linhas_limite_superior():
    grid = [[1] for _ in range(100)]
    assert max_fill(grid, 1) == 100


def test_r1_grid_100_linhas_com_capacidade_10():
    grid = [[1] for _ in range(100)]
    # cada linha ceil(1/10) = 1
    assert max_fill(grid, 10) == 100


def test_r1_grid_100_por_100_todos_cheios_capacidade_1():
    grid = [[1] * 100 for _ in range(100)]
    assert max_fill(grid, 1) == 10000


def test_r1_grid_100_por_100_todos_cheios_capacidade_10():
    grid = [[1] * 100 for _ in range(100)]
    # ceil(100/10) = 10 por linha, 100 linhas
    assert max_fill(grid, 10) == 1000


def test_r1_grid_100_por_100_todos_vazios():
    grid = [[0] * 100 for _ in range(100)]
    assert max_fill(grid, 7) == 0


def test_r1_linha_de_comprimento_100_com_um_pouco_de_agua():
    grid = [[0] * 99 + [1]]
    assert max_fill(grid, 10) == 1


def test_r1_resultado_e_inteiro():
    grid = [[1, 0, 1], [0, 1, 1]]
    resultado = max_fill(grid, 2)
    assert isinstance(resultado, int)


def test_r1_resultado_igual_a_soma_de_ceil_por_linha_comparacao_direta():
    grid = [[1, 1, 0, 1], [0, 0, 0, 0], [1, 1, 1, 1, 1], [1]]
    capacidade = 3
    esperado = sum(math.ceil(sum(l) / capacidade) for l in grid)
    assert max_fill(grid, capacidade) == esperado


def test_r1_nao_modifica_o_grid_de_entrada():
    grid = [[1, 0, 1], [1, 1, 1]]
    copia = [list(l) for l in grid]
    max_fill(grid, 2)
    assert grid == copia


def test_r1_capacidade_como_float_inteiro_equivalente():
    # Comportamento atual: divisão true, ceil; 4/2.0 == 2.0 -> 2
    assert max_fill([[1, 1, 1, 1]], 2.0) == 2


def test_r1_capacidade_fracionaria_arredonda_para_cima():
    # sum=3, capacity=2.5 -> ceil(1.2) == 2
    assert max_fill([[1, 1, 1]], 2.5) == 2


# ---------------------------------------------------------------------------
# R1 — Comportamento com entradas inválidas (o código atual não valida)
# ---------------------------------------------------------------------------

def test_r1_capacidade_zero_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        max_fill([[1, 0]], 0)


def test_r1_grid_vazio_retorna_zero():
    # sum([]) == 0
    assert max_fill([], 3) == 0


def test_r1_linha_vazia_contribui_zero():
    assert max_fill([[]], 3) == 0


def test_r1_linhas_vazias_multiplas_contribuem_zero():
    assert max_fill([[], [], []], 3) == 0
