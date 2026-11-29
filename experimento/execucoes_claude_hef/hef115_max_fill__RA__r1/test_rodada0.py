import math
import pytest

from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2_docstring():
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_docstring_grade_vazia():
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# ---------------------------------------------------------------------------
# R1 - Cálculo: soma por linha, divisão por capacidade com teto (ceil)
# ---------------------------------------------------------------------------

def test_r1_linha_exatamente_divisivel_pela_capacidade():
    # soma=4, capacidade=2 -> ceil(2.0)=2
    assert max_fill([[1, 1, 1, 1]], 2) == 2


def test_r1_linha_um_acima_da_capacidade_arredonda_para_cima():
    # soma=3, capacidade=2 -> ceil(1.5)=2
    assert max_fill([[1, 1, 1]], 2) == 2


def test_r1_linha_um_abaixo_da_capacidade_arredonda_para_cima():
    # soma=1, capacidade=2 -> ceil(0.5)=1
    assert max_fill([[0, 1]], 2) == 1


def test_r1_soma_igual_a_capacidade_gera_uma_descida():
    assert max_fill([[1, 1, 0]], 2) == 1


def test_r1_soma_um_acima_da_capacidade_gera_duas_descidas():
    assert max_fill([[1, 1, 1]], 2) == 2


def test_r1_soma_um_abaixo_da_capacidade_gera_uma_descida():
    assert max_fill([[1, 0, 0]], 2) == 1


def test_r1_linha_sem_agua_nao_contribui():
    assert max_fill([[0, 0, 0]], 3) == 0


def test_r1_somatorio_entre_linhas():
    # linha1: soma 2, cap 2 -> 1 ; linha2: soma 3, cap 2 -> 2 ; total 3
    grid = [[1, 1], [1, 1, 1]]
    assert max_fill(grid, 2) == 3


def test_r1_linhas_zeradas_intercaladas_nao_alteram_total():
    grid = [[0, 0], [1, 1], [0, 0], [1, 0]]
    assert max_fill(grid, 2) == 2


# ---------------------------------------------------------------------------
# R1 - Valores-limite de capacidade (1 e 10)
# ---------------------------------------------------------------------------

def test_r1_capacidade_minima_1():
    grid = [[1, 1, 1], [0, 1, 0]]
    # cap=1 -> soma 3 + soma 1 = 4
    assert max_fill(grid, 1) == 4


def test_r1_capacidade_maxima_10():
    grid = [[1] * 10, [1] * 11]
    # linha1: ceil(10/10)=1 ; linha2: ceil(11/10)=2
    assert max_fill(grid, 10) == 3


def test_r1_capacidade_10_com_linha_menor_que_capacidade():
    assert max_fill([[1, 1, 0]], 10) == 1


# ---------------------------------------------------------------------------
# R1 - Valores-limite de tamanho da grade (1 linha, 1 coluna, 100x100)
# ---------------------------------------------------------------------------

def test_r1_grade_minima_uma_linha_uma_coluna_com_agua():
    assert max_fill([[1]], 1) == 1


def test_r1_grade_minima_uma_linha_uma_coluna_sem_agua():
    assert max_fill([[0]], 1) == 0


def test_r1_grade_uma_linha_varias_colunas():
    assert max_fill([[1, 0, 1, 0, 1]], 2) == 2


def test_r1_grade_varias_linhas_uma_coluna():
    grid = [[1], [0], [1], [1]]
    # cada linha: ceil(1/1)=1 para as com água -> total 3
    assert max_fill(grid, 1) == 3


def test_r1_grade_maxima_100_por_100_todos_uns():
    grid = [[1] * 100 for _ in range(100)]
    # cada linha: ceil(100/cap); com cap=10 -> 10 por linha -> 1000
    assert max_fill(grid, 10) == 1000


def test_r1_grade_maxima_100_por_100_sem_agua():
    grid = [[0] * 100 for _ in range(100)]
    assert max_fill(grid, 3) == 0


def test_r1_grade_maxima_100_linhas_uma_coluna():
    grid = [[1] for _ in range(100)]
    assert max_fill(grid, 1) == 100


# ---------------------------------------------------------------------------
# R1 - Entradas com valores 0 e 1 em todas as posições
# ---------------------------------------------------------------------------

def test_r1_todas_as_posicoes_cheias():
    grid = [[1, 1, 1], [1, 1, 1]]
    # cada linha soma 3, cap 2 -> 2 por linha -> 4
    assert max_fill(grid, 2) == 4


def test_r1_apenas_ultima_posicao_com_agua():
    assert max_fill([[0, 0, 0, 1]], 1) == 1


def test_r1_apenas_primeira_posicao_com_agua():
    assert max_fill([[1, 0, 0, 0]], 1) == 1


# ---------------------------------------------------------------------------
# R1 - Caminho de retorno: sum([...]) de lista vazia de linhas
# ---------------------------------------------------------------------------

def test_r1_lista_de_linhas_vazia_retorna_zero():
    # Comportamento atual: sum([]) == 0
    assert max_fill([], 3) == 0


# ---------------------------------------------------------------------------
# R1 - Entradas fora das constraints (comportamento atual preservado)
# ---------------------------------------------------------------------------

def test_r1_capacidade_zero_levanta_zero_division_error():
    # Comportamento atual: divisão por zero ao calcular sum(arr)/0
    with pytest.raises(ZeroDivisionError):
        max_fill([[1, 0]], 0)


def test_r1_capacidade_negativa_produz_teto_negativo():
    # Comportamento atual: math.ceil(2/-1) == -2
    assert max_fill([[1, 1]], -1) == -2


def test_r1_valor_fora_de_0_1_e_somado_como_inteiro():
    # Comportamento atual: o código soma os valores sem validar 0|1
    assert max_fill([[2, 3]], 5) == 1


def test_r1_linhas_de_tamanhos_diferentes_sao_aceitas():
    # Constraint diz "mesmo comprimento", mas o código não valida
    grid = [[1, 1, 1], [1]]
    assert max_fill(grid, 2) == 3


def test_r1_capacidade_float_usa_divisao_real():
    # Comportamento atual: ceil(3/1.5) == 2
    assert max_fill([[1, 1, 1]], 1.5) == 2


def test_r1_grade_com_lista_vazia_interna():
    # Linha vazia: sum([])=0 -> ceil(0/cap)=0
    assert max_fill([[], [1]], 1) == 1


def test_r1_matches_formula_de_referencia():
    grid = [[0, 1, 1, 0, 1], [1, 1, 1, 1, 1], [0, 0, 0, 0, 0]]
    cap = 3
    esperado = sum(math.ceil(sum(linha) / cap) for linha in grid)
    assert max_fill(grid, cap) == esperado == 3
