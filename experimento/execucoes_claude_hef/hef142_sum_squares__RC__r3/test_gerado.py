import pytest
from alvo import sum_squares


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_pequena():
    # índices 0,1,2 -> 0 é múltiplo de 3 (quadrado), 1 e 2 mantidos
    # 1**2 + 2 + 3 = 1 + 2 + 3 = 6
    assert sum_squares([1, 2, 3]) == 6


def test_r1_exemplo_lista_vazia():
    assert sum_squares([]) == 0


def test_r1_exemplo_com_negativos():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


# ---------------------------------------------------------------------------
# R1 — Caminho: índice múltiplo de 3 (quadrado)
# ---------------------------------------------------------------------------

def test_r1_indice_0_e_elevado_ao_quadrado():
    # único elemento, índice 0 (múltiplo de 3)
    assert sum_squares([3]) == 9


def test_r1_indice_3_e_elevado_ao_quadrado():
    # índices 0..3; índice 3 é múltiplo de 3 -> quadrado
    # índice 0: 0**2=0 ; 1 ; 2 ; 3: 4**2=16 -> 0+1+2+16 = 19
    assert sum_squares([0, 1, 2, 4]) == 19


def test_r1_indice_multiplo_de_3_nao_multiplo_de_4_usa_quadrado():
    # índice 3 não é múltiplo de 4, mas é de 3 -> quadrado (não cubo)
    lst = [0, 0, 0, 2]
    assert sum_squares(lst) == 4  # 2**2


def test_r1_indice_6_quadrado():
    # índice 6 é múltiplo de 3 (não de 4) -> quadrado
    lst = [0, 0, 0, 0, 0, 0, 5]
    assert sum_squares(lst) == 25


# ---------------------------------------------------------------------------
# R1 — Caminho: índice múltiplo de 4 e não de 3 (cubo)
# ---------------------------------------------------------------------------

def test_r1_indice_4_e_elevado_ao_cubo():
    # índice 4: múltiplo de 4, não de 3 -> cubo
    lst = [0, 0, 0, 0, 2]
    assert sum_squares(lst) == 8  # 2**3


def test_r1_indice_8_e_elevado_ao_cubo():
    lst = [0] * 8 + [3]
    assert sum_squares(lst) == 27  # 3**3


def test_r1_indice_12_nao_eh_cubo_por_ser_multiplo_de_3():
    # índice 12: múltiplo de 3 e de 4 -> ramo do quadrado tem precedência
    lst = [0] * 12 + [3]
    assert sum_squares(lst) == 9  # 3**2


def test_r1_indice_12_com_valor_dois():
    lst = [0] * 12 + [2]
    assert sum_squares(lst) == 4  # 2**2, não 2**3


# ---------------------------------------------------------------------------
# R1 — Caminho: índice nem múltiplo de 3 nem de 4 (mantido)
# ---------------------------------------------------------------------------

def test_r1_indice_1_e_mantido():
    lst = [0, 7]
    assert sum_squares(lst) == 7


def test_r1_indice_2_e_mantido():
    lst = [0, 0, 5]
    assert sum_squares(lst) == 5


def test_r1_indice_5_e_mantido():
    lst = [0] * 5 + [4]
    assert sum_squares(lst) == 4


def test_r1_indice_7_e_mantido():
    lst = [0] * 7 + [4]
    assert sum_squares(lst) == 4


# ---------------------------------------------------------------------------
# R1 — Valores-limite ao redor de múltiplos de 3 e 4
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("idx", [2, 4, 5])
def test_r1_limites_vizinhos_de_3_e_4_nao_sao_alterados_indevidamente(idx):
    # índices vizinhos: 2 (mantido), 4 (cubo), 5 (mantido)
    lst = [0] * idx + [10]
    result = sum_squares(lst)
    if idx == 4:
        assert result == 1000
    else:
        assert result == 10


def test_r1_limite_indice_3_quadrado_vs_indice_4_cubo():
    # posição 3 -> quadrado; posição 4 -> cubo
    lst = [0, 0, 0, 2, 3]
    assert sum_squares(lst) == 4 + 27  # 2**2 + 3**3


# ---------------------------------------------------------------------------
# R1 — Valores especiais: zero, negativos, grandes
# ---------------------------------------------------------------------------

def test_r1_zeros_resultam_em_zero():
    assert sum_squares([0, 0, 0, 0, 0]) == 0


def test_r1_negativo_no_indice_multiplo_de_3_vira_positivo():
    # -2**2 = 4
    assert sum_squares([-2]) == 4


def test_r1_negativo_no_indice_multiplo_de_4_mantem_sinal():
    # (-2)**3 = -8
    lst = [0, 0, 0, 0, -2]
    assert sum_squares(lst) == -8


def test_r1_negativo_no_indice_comum_mantido():
    assert sum_squares([0, -9]) == -9


def test_r1_lista_com_um_elemento_no_indice_0():
    assert sum_squares([7]) == 49


def test_r1_lista_grande_valores_inteiros():
    lst = list(range(10))
    # índices 0,3,6,9 -> quadrado: 0,9,36,81 => 126
    # índice 4,8 -> cubo: 64, 512 => 576
    # demais (1,2,5,7): 1+2+5+7 = 15
    assert sum_squares(lst) == 126 + 576 + 15


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada
# ---------------------------------------------------------------------------

def test_r1_entrada_tupla_funciona_como_sequencia():
    assert sum_squares((1, 2, 3)) == 6


def test_r1_lista_nao_eh_modificada():
    lst = [1, 2, 3, 4, 5]
    copia = list(lst)
    sum_squares(lst)
    assert lst == copia


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares([1, "a", 3])


def test_r1_float_no_indice_multiplo_de_3_eh_elevado_ao_quadrado():
    # float também suporta ** ; resultado float
    assert sum_squares([1.5]) == pytest.approx(2.25)
