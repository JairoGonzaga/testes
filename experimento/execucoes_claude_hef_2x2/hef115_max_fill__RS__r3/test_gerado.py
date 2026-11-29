import pytest
from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento de referência)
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
# R1 — Caminhos do código: math.ceil(sum(arr)/capacity) por linha, somado
# ---------------------------------------------------------------------------

def test_r1_linha_vazia_retorna_zero_bucket_capacity_1():
    # sum=0 -> ceil(0/1)=0
    assert max_fill([[0, 0, 0]], 1) == 0


def test_r1_uma_linha_com_um_unico_balde():
    # sum=1, capacity=10 -> ceil(0.1)=1
    assert max_fill([[1, 0, 0]], 10) == 1


def test_r1_uma_linha_cheia_capacidade_igual_ao_tamanho():
    # sum=4, capacity=4 -> ceil(1.0)=1 (divisão exata, sem arredondamento extra)
    assert max_fill([[1, 1, 1, 1]], 4) == 1


def test_r1_uma_linha_um_a_mais_que_a_capacidade():
    # sum=5, capacity=4 -> ceil(1.25)=2 (limite logo acima de múltiplo)
    assert max_fill([[1, 1, 1, 1, 1]], 4) == 2


def test_r1_uma_linha_um_a_menos_que_multiplo_da_capacidade():
    # sum=3, capacity=4 -> ceil(0.75)=1
    assert max_fill([[1, 1, 1, 0]], 4) == 1


def test_r1_soma_exatamente_multiplo_da_capacidade():
    # sum=6, capacity=3 -> ceil(2.0)=2
    assert max_fill([[1, 1, 1, 1, 1, 1]], 3) == 2


def test_r1_soma_um_acima_de_multiplo_da_capacidade():
    # sum=7, capacity=3 -> ceil(2.33)=3
    assert max_fill([[1, 1, 1, 1, 1, 1, 1]], 3) == 3


def test_r1_varias_linhas_soma_das_contribuicoes():
    # linhas: sum=2,cap=2->1 ; sum=3,cap=2->2 ; sum=0,cap=2->0 => 3
    grid = [[1, 1], [1, 1, 1], [0, 0]]
    assert max_fill(grid, 2) == 3


def test_r1_linhas_independentes_nao_compartilham_baldes():
    # Cada linha é esvaziada separadamente: [1,1] e [1,1] com cap=3 => 1+1=2
    # (se fossem somadas e depois divididas daria ceil(4/3)=2 também, então
    # usamos caso distinto: [1,0,0,0,0,1] sum=2 cap=3 -> 1 ; repetido 2x => 2)
    grid = [[1, 0, 0, 0, 0, 1], [1, 0, 0, 0, 0, 1]]
    assert max_fill(grid, 3) == 2


def test_r1_capacidade_maxima_permitida_10():
    # sum=10, cap=10 -> 1 ; sum=11, cap=10 -> 2
    grid = [[1] * 10, [1] * 11]
    assert max_fill(grid, 10) == 3


def test_r1_capacidade_minima_permitida_1():
    # com capacidade 1, cada unidade de água exige um balde
    grid = [[1, 1, 0], [1, 0, 1], [0, 0, 0]]
    assert max_fill(grid, 1) == 4


def test_r1_grade_de_uma_unica_celula_com_agua():
    assert max_fill([[1]], 1) == 1


def test_r1_grade_de_uma_unica_celula_sem_agua():
    assert max_fill([[0]], 1) == 0


def test_r1_grade_de_uma_unica_celula_capacidade_maxima():
    assert max_fill([[1]], 10) == 1


def test_r1_grade_grande_100_linhas_vazias():
    grid = [[0] * 100 for _ in range(100)]
    assert max_fill(grid, 1) == 0


def test_r1_grade_grande_100_linhas_cheias_capacidade_1():
    # cada linha sum=100, cap=1 -> 100 por linha => 10000
    grid = [[1] * 100 for _ in range(100)]
    assert max_fill(grid, 1) == 10000


def test_r1_grade_grande_100_linhas_cheias_capacidade_10():
    # cada linha sum=100, cap=10 -> 10 por linha => 1000
    grid = [[1] * 100 for _ in range(100)]
    assert max_fill(grid, 10) == 1000


def test_r1_grade_com_100_colunas_uma_linha():
    grid = [[1] * 100]
    assert max_fill(grid, 7) == 15  # ceil(100/7)=15


# ---------------------------------------------------------------------------
# R1 — Comportamento com entradas fora das restrições (fixa o que o código faz)
# ---------------------------------------------------------------------------

def test_r1_capacidade_zero_levanta_zero_division_error():
    # Fora da constraint (capacity >= 1); o código divide por capacity.
    with pytest.raises(ZeroDivisionError):
        max_fill([[1, 0]], 0)


def test_r1_capacidade_negativa_gera_resultado_negativo():
    # Fora da constraint; o código não valida e ceil de valor negativo é aceito.
    # sum=2, cap=-1 -> ceil(-2.0) = -2
    assert max_fill([[1, 1]], -1) == -2


def test_r1_grade_vazia_retorna_zero():
    # Fora da constraint (grid.length >= 1); sum([]) == 0.
    assert max_fill([], 3) == 0


def test_r1_linha_vazia_dentro_da_grade_retorna_zero():
    # Fora da constraint; linha sem colunas tem sum=0 -> contribui 0.
    assert max_fill([[]], 3) == 0


def test_r1_valor_nao_binario_e_somado_como_inteiro():
    # Fora da constraint (grid[i][j] deveria ser 0|1); o código soma os valores.
    # sum=5, cap=2 -> ceil(2.5)=3
    assert max_fill([[2, 3]], 2) == 3


def test_r1_capacidade_float_e_aceita():
    # Fora da constraint (inteiro); divisão float e ceil continuam funcionando.
    # sum=3, cap=2.0 -> ceil(1.5)=2
    assert max_fill([[1, 1, 1]], 2.0) == 2
