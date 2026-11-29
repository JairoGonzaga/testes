import pytest
from alvo import sum_squares


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_pequena():
    # [1,2,3]: idx0 -> 1^2=1, idx1 -> 2, idx2 -> 3 => 1+2+3 = 6
    assert sum_squares([1, 2, 3]) == 6


def test_r1_exemplo_lista_vazia():
    assert sum_squares([]) == 0


def test_r1_exemplo_lista_com_negativos():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


# ---------------------------------------------------------------------------
# R1 — Ramo `i % 3 == 0` (quadrado): índices 0, 3, 6, ...
# ---------------------------------------------------------------------------

def test_r1_indice_0_e_elevado_ao_quadrado():
    # único elemento, índice 0 (múltiplo de 3) -> quadrado
    assert sum_squares([3]) == 9


def test_r1_indice_3_e_elevado_ao_quadrado():
    # índice 3 é múltiplo de 3 (e não de 4) -> quadrado, não cubo
    lst = [0, 0, 0, 2]
    assert sum_squares(lst) == 4  # 2^2


def test_r1_indice_6_e_elevado_ao_quadrado():
    lst = [0, 0, 0, 0, 0, 0, 3]
    assert sum_squares(lst) == 9  # 3^2


def test_r1_indice_12_multiplo_de_3_e_4_usa_quadrado():
    # índice 12 é múltiplo de 3 e de 4: a condição `i % 3 == 0` tem precedência
    lst = [0] * 12 + [2]
    assert sum_squares(lst) == 4  # 2^2, não 2^3 = 8


# ---------------------------------------------------------------------------
# R1 — Ramo `i % 4 == 0 and i % 3 != 0` (cubo): índices 4, 8, 16, 20, ...
# ---------------------------------------------------------------------------

def test_r1_indice_4_e_elevado_ao_cubo():
    lst = [0, 0, 0, 0, 2]
    assert sum_squares(lst) == 8  # 2^3


def test_r1_indice_8_e_elevado_ao_cubo():
    lst = [0] * 8 + [3]
    assert sum_squares(lst) == 27  # 3^3


def test_r1_indice_16_e_elevado_ao_cubo():
    lst = [0] * 16 + [2]
    assert sum_squares(lst) == 8  # 2^3


def test_r1_indice_4_com_valor_negativo_cubo_preserva_sinal():
    lst = [0, 0, 0, 0, -2]
    assert sum_squares(lst) == -8  # (-2)^3


# ---------------------------------------------------------------------------
# R1 — Ramo else: índices não múltiplos de 3 nem de 4 (valor inalterado)
# ---------------------------------------------------------------------------

def test_r1_indice_1_nao_e_alterado():
    assert sum_squares([0, 7]) == 7


def test_r1_indice_2_nao_e_alterado():
    assert sum_squares([0, 0, 5]) == 5


def test_r1_indice_5_nao_e_alterado():
    lst = [0] * 5 + [4]
    assert sum_squares(lst) == 4


def test_r1_indice_7_nao_e_alterado():
    lst = [0] * 7 + [-6]
    assert sum_squares(lst) == -6


# ---------------------------------------------------------------------------
# Valores-limite dos dois lados das comparações de módulo
# (i % 3 == 0 vs != 0 ; i % 4 == 0 vs != 0)
# ---------------------------------------------------------------------------

def test_r1_limite_indice_imediatamente_antes_de_3_nao_alterado():
    # índice 2: nem múltiplo de 3 nem de 4 -> inalterado
    assert sum_squares([1, 1, 4]) == 1 + 1 + 4


def test_r1_limite_indice_imediatamente_depois_de_3_nao_alterado():
    # índice 4 é múltiplo de 4 (cubo), índice 3 é quadrado; índice 4 vira cubo
    lst = [0, 0, 0, 0, 2]
    assert sum_squares(lst) == 8


def test_r1_limite_indice_3_multiplo_de_3_nao_de_4_vira_quadrado():
    # lado "== 0" da condição de 3 (verdadeiro): quadrado
    lst = [0, 0, 0, 3]
    assert sum_squares(lst) == 9


def test_r1_limite_indice_4_multiplo_de_4_nao_de_3_vira_cubo():
    # lado "!= 0" da condição de 3 (verdadeiro) e "== 0" de 4: cubo
    lst = [0, 0, 0, 0, 3]
    assert sum_squares(lst) == 27


def test_r1_limite_indice_12_nao_passa_no_ramo_cubo():
    # índice 12: i%4==0 é verdadeiro mas i%3!=0 é falso -> não cubo
    lst = [0] * 12 + [3]
    assert sum_squares(lst) == 9  # 3^2 (ramo do quadrado)


def test_r1_limite_indice_9_multiplo_de_3_nao_de_4_quadrado():
    lst = [0] * 9 + [3]
    assert sum_squares(lst) == 9  # 3^2


# ---------------------------------------------------------------------------
# R1 — Laço/retorno: soma de todas as entradas, inclusive zeros e valores grandes
# ---------------------------------------------------------------------------

def test_r1_lista_unitaria_zero():
    assert sum_squares([0]) == 0


def test_r1_lista_so_com_zeros():
    assert sum_squares([0, 0, 0, 0, 0]) == 0


def test_r1_lista_so_com_negativos_pequena():
    # idx0 -> (-1)^2=1, idx1 -> -2, idx2 -> -3 => 1-2-3 = -4
    assert sum_squares([-1, -2, -3]) == -4


def test_r1_valores_grandes_sao_somados_corretamente():
    # idx0 -> 1000^2 = 1_000_000 ; idx1 -> 1000
    assert sum_squares([1000, 1000]) == 1_000_000 + 1000


def test_r1_lista_de_tamanho_13_cobre_varios_ramos():
    # índices 0..12 com valores 1..13 (somente índices até 12 usados)
    lst = list(range(1, 14))  # 13 elementos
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
# Entradas inválidas: o código não as trata explicitamente, então o
# comportamento atual é o de propagar a exceção nativa do Python.
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_none_levanta_typeerror():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_entrada_invalida_elemento_nao_numerico_levanta_typeerror():
    # idx0 -> "a"**2 gera TypeError
    with pytest.raises(TypeError):
        sum_squares(["a", 1])
