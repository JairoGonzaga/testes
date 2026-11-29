import pytest
from alvo import sum_squares


# ---------------------------------------------------------------------------
# R1 — Regra geral (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_tres_elementos():
    # [1,2,3]: idx0 -> 1**2=1, idx1 -> 2, idx2 -> 3  => 6
    assert sum_squares([1, 2, 3]) == 6


def test_r1_exemplo_lista_vazia():
    assert sum_squares([]) == 0


def test_r1_exemplo_lista_com_negativos():
    # idx0 -> (-1)**2=1, idx1 -> -5, idx2 -> 2, idx3 -> (-1)**3=-1, idx4 -> -5
    # Ver R2/R3 para detalhes; soma = 1 - 5 + 2 - 1 - 5 = -8 ... ver abaixo
    # Código atual: idx3 (múltiplo de 3? não; múltiplo de 4? sim) -> cubo
    # idx0 múltiplo de 3 -> quadrado (1). idx3 múltiplo de 3 -> quadrado (1).
    # Resultado: 1 + (-5) + 2 + 1 + (-5) = -6
    assert sum_squares([-1, -5, 2, -1, -5]) == -6


# ---------------------------------------------------------------------------
# R2 — Índice múltiplo de 3 => elemento elevado ao quadrado
# ---------------------------------------------------------------------------

def test_r2_indice_zero_eleva_ao_quadrado():
    assert sum_squares([3]) == 9


def test_r2_indice_tres_eleva_ao_quadrado():
    # índices 0..3, apenas índice 3 importa (valor 4)
    lst = [0, 0, 0, 4]
    # idx0 -> 0, idx3 -> 16 ; demais 0
    assert sum_squares(lst) == 16


def test_r2_indice_seis_eleva_ao_quadrado():
    lst = [0, 0, 0, 0, 0, 0, 5]
    # idx6 múltiplo de 3 (não de 4) -> 25
    assert sum_squares(lst) == 25


def test_r2_quadrado_de_negativo_e_positivo():
    lst = [-3, 0, 0]
    assert sum_squares(lst) == 9


# ---------------------------------------------------------------------------
# R3 — Índice múltiplo de 4 e não de 3 => elemento elevado ao cubo
# ---------------------------------------------------------------------------

def test_r3_indice_quatro_eleva_ao_cubo():
    lst = [0, 0, 0, 0, 2]
    # idx4 múltiplo de 4, não de 3 -> 2**3 = 8
    assert sum_squares(lst) == 8


def test_r3_indice_oito_eleva_ao_cubo():
    lst = [0] * 8 + [3]
    # idx8 múltiplo de 4, não de 3 -> 27
    assert sum_squares(lst) == 27


def test_r3_cubo_de_negativo():
    lst = [0, 0, 0, 0, -2]
    # (-2)**3 = -8
    assert sum_squares(lst) == -8


def test_r3_indice_doze_nao_usa_cubo_mas_quadrado():
    # idx12 é múltiplo de 3 e de 4: R2 tem prioridade (quadrado), não cubo
    lst = [0] * 12 + [2]
    assert sum_squares(lst) == 4


# ---------------------------------------------------------------------------
# R1 (cont.) — Índices que não são múltiplos de 3 nem de 4 mantêm o valor
# ---------------------------------------------------------------------------

def test_r1_indices_nao_multiplos_mantem_valor():
    # idx1 e idx2 não são múltiplos de 3 nem de 4 -> valores inalterados
    lst = [0, 7, 9]
    assert sum_squares(lst) == 16


def test_r1_indice_um_mantem_valor_com_negativo():
    lst = [0, -4, 0]
    assert sum_squares(lst) == -4


def test_r1_indices_cinco_sete_mantem_valor():
    lst = [0, 0, 0, 0, 0, 3, 0, 5]
    # idx3 e idx0 zero; idx5 e idx7 não são múltiplos -> valores mantidos (3 + 5)
    assert sum_squares(lst) == 8


# ---------------------------------------------------------------------------
# Valores-limite e casos de contorno do laço
# ---------------------------------------------------------------------------

def test_r1_lista_um_elemento():
    # só idx0 (múltiplo de 3) -> quadrado
    assert sum_squares([5]) == 25


def test_r1_lista_dois_elementos_limite_antes_do_primeiro_quadrado_extra():
    # idx0 -> quadrado, idx1 -> mantido
    assert sum_squares([2, 3]) == 4 + 3


def test_r1_limite_logo_antes_do_indice_tres():
    # idx2 não é múltiplo de 3 nem de 4 -> mantido
    assert sum_squares([1, 1, 4]) == 1 + 1 + 4


def test_r1_limite_logo_apos_indice_tres():
    # idx4 é múltiplo de 4 -> cubo
    assert sum_squares([0, 0, 0, 0, 3]) == 27


def test_r1_lista_longa_ate_indice_treze():
    # Verificação de múltiplos ao longo de uma lista maior
    lst = list(range(14))  # 0..13
    esperado = 0
    for i, v in enumerate(lst):
        if i % 3 == 0:
            esperado += v ** 2
        elif i % 4 == 0:
            esperado += v ** 3
        else:
            esperado += v
    assert sum_squares(lst) == esperado


# ---------------------------------------------------------------------------
# Entradas de valores zero e grandes
# ---------------------------------------------------------------------------

def test_r1_todos_zeros():
    assert sum_squares([0, 0, 0, 0, 0]) == 0


def test_r1_inteiros_grandes():
    # idx0 -> 1000**2 = 1_000_000 ; idx1 -> 1000 mantido
    assert sum_squares([1000, 1000]) == 1_000_000 + 1000


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: propagação de exceções Python)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(["a", 1, 2])


def test_r1_string_como_lista_levanta_type_error():
    # 'abc' -> idx0 'a'**2 gera TypeError
    with pytest.raises(TypeError):
        sum_squares("abc")
