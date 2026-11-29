import pytest
from alvo import sum_squares


# ---------------------------------------------------------------------------
# R1 — Exemplos da especificação
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_tres_elementos():
    # índices 0,1,2: idx0 (múltiplo de 3) -> 1**2=1; idx1 -> 2; idx2 -> 3
    assert sum_squares([1, 2, 3]) == 6


def test_r1_exemplo_lista_vazia():
    assert sum_squares([]) == 0


def test_r1_exemplo_lista_com_negativos():
    assert sum_squares([-1, -5, 2, -1, -5]) == -126


# ---------------------------------------------------------------------------
# R1 — Caminho: laço não executa (lista vazia), retorno de soma vazia
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero_inteiro():
    resultado = sum_squares([])
    assert resultado == 0
    assert isinstance(resultado, int)


# ---------------------------------------------------------------------------
# R1 — Caminho if (i % 3 == 0): elemento é elevado ao quadrado
# ---------------------------------------------------------------------------

def test_r1_indice_0_multiplo_de_3_eleva_ao_quadrado():
    # índice 0 é múltiplo de 3 -> quadrado
    assert sum_squares([3]) == 9


def test_r1_indice_3_multiplo_de_3_eleva_ao_quadrado():
    # índice 3 é múltiplo de 3 (e de 4? não) -> quadrado
    lst = [0, 0, 0, 2]
    assert sum_squares(lst) == 4


def test_r1_indice_6_multiplo_de_3_nao_4_eleva_ao_quadrado():
    lst = [0, 0, 0, 0, 0, 0, 5]
    assert sum_squares(lst) == 25


def test_r1_indice_12_multiplo_de_3_e_4_usa_quadrado_nao_cubo():
    # índice 12 é múltiplo de 3 e de 4: o ramo if (3) tem precedência -> quadrado
    lst = [0] * 12 + [2]
    assert sum_squares(lst) == 4


def test_r1_indice_0_negativo_quadrado_positivo():
    assert sum_squares([-4]) == 16


# ---------------------------------------------------------------------------
# R1 — Caminho elif (i % 4 == 0 and i % 3 != 0): elemento é elevado ao cubo
# ---------------------------------------------------------------------------

def test_r1_indice_4_multiplo_de_4_nao_3_eleva_ao_cubo():
    lst = [0, 0, 0, 0, 2]  # índice 4 -> 2**3 = 8
    assert sum_squares(lst) == 8


def test_r1_indice_8_multiplo_de_4_nao_3_eleva_ao_cubo():
    lst = [0] * 8 + [3]  # índice 8 -> 3**3 = 27
    assert sum_squares(lst) == 27


def test_r1_cubo_de_negativo_preserva_sinal():
    lst = [0, 0, 0, 0, -2]  # índice 4 -> (-2)**3 = -8
    assert sum_squares(lst) == -8


def test_r1_cubo_de_zero_no_indice_4():
    lst = [0, 0, 0, 0, 0]
    assert sum_squares(lst) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho else: elemento permanece inalterado
# ---------------------------------------------------------------------------

def test_r1_indice_1_nao_multiplo_de_3_nem_4_mantem_valor():
    lst = [0, 7]  # índice 1 -> 7 inalterado
    assert sum_squares(lst) == 7


def test_r1_indice_2_nao_multiplo_de_3_nem_4_mantem_valor():
    lst = [0, 0, 5]  # índice 2 -> 5 inalterado
    assert sum_squares(lst) == 5


def test_r1_indice_5_nao_multiplo_de_3_nem_4_mantem_valor():
    lst = [0] * 5 + [-9]  # índice 5 -> -9 inalterado
    assert sum_squares(lst) == -9


def test_r1_indice_7_nao_multiplo_de_3_nem_4_mantem_valor():
    lst = [0] * 7 + [4]  # índice 7 -> 4 inalterado
    assert sum_squares(lst) == 4


# ---------------------------------------------------------------------------
# R1 — Valores-limite de índice (fronteira entre os ramos)
# ---------------------------------------------------------------------------

def test_r1_limite_indice_2_nao_entra_no_ramo_quadrado():
    # índice 2 (anterior ao 3) deve ser else (inalterado), não quadrado
    lst = [0, 0, 3]
    assert sum_squares(lst) == 3


def test_r1_limite_indice_3_entra_no_ramo_quadrado():
    # índice 3 (primeiro após 2) deve ser quadrado
    lst = [0, 0, 0, 3]
    assert sum_squares(lst) == 9


def test_r1_limite_indice_3_nao_entra_no_ramo_cubo():
    # índice 3 é múltiplo de 3 e não de 4: ramo quadrado, não cubo
    lst = [0, 0, 0, 2]
    assert sum_squares(lst) != 8
    assert sum_squares(lst) == 4


def test_r1_limite_indice_4_entra_no_ramo_cubo():
    lst = [0, 0, 0, 0, 3]  # índice 4 -> 27
    assert sum_squares(lst) == 27


def test_r1_limite_indice_4_nao_entra_no_ramo_quadrado():
    lst = [0, 0, 0, 0, 3]
    assert sum_squares(lst) != 9


def test_r1_limite_indice_5_volta_para_else():
    lst = [0, 0, 0, 0, 0, 3]  # índice 5 -> inalterado
    assert sum_squares(lst) == 3


def test_r1_limite_indice_6_entra_no_ramo_quadrado():
    lst = [0] * 6 + [3]  # índice 6 -> 9
    assert sum_squares(lst) == 9


# ---------------------------------------------------------------------------
# R1 — Condição composta: i % 4 == 0 e i % 3 != 0 (ambos os lados)
# ---------------------------------------------------------------------------

def test_r1_condicao_composta_multiplo_4_e_3_nao_cai_no_cubo():
    # índice 12: i%4==0 é verdadeiro, mas i%3!=0 é falso -> não cubo
    lst = [0] * 12 + [5]
    assert sum_squares(lst) == 25  # tratado pelo primeiro ramo (quadrado)


def test_r1_condicao_composta_multiplo_4_nao_3_cai_no_cubo():
    # índice 8: i%4==0 verdadeiro e i%3!=0 verdadeiro -> cubo
    lst = [0] * 8 + [5]
    assert sum_squares(lst) == 125


# ---------------------------------------------------------------------------
# R1 — Entradas com tipos e tamanhos variados
# ---------------------------------------------------------------------------

def test_r1_lista_um_elemento_zero():
    assert sum_squares([0]) == 0


def test_r1_lista_um_elemento_negativo_quadrado():
    assert sum_squares([-3]) == 9


def test_r1_lista_longa_acumula_todos_os_ramos():
    # índices 0..11 com valores 1..12
    lst = list(range(1, 13))
    esperado = 0
    for i, v in enumerate(lst):
        if i % 3 == 0:
            esperado += v ** 2
        elif i % 4 == 0 and i % 3 != 0:
            esperado += v ** 3
        else:
            esperado += v
    assert sum_squares(lst) == esperado


def test_r1_lista_com_todos_zeros():
    assert sum_squares([0] * 20) == 0


def test_r1_lista_grande_valores_pequenos():
    lst = [1] * 100
    # contagem: quadrados em múltiplos de 3 (34 posições: 0..99 -> 34),
    # cubos em múltiplos de 4 não de 3 (25 múltiplos de 4 menos 9 de 12 = 8? ver cálculo)
    esperado = 0
    for i in range(100):
        if i % 3 == 0:
            esperado += 1
        elif i % 4 == 0 and i % 3 != 0:
            esperado += 1
        else:
            esperado += 1
    assert sum_squares(lst) == esperado


def test_r1_valores_grandes_nao_alteram_logica():
    assert sum_squares([10, 0, 0, 10]) == 100 + 0 + 0 + 100


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sum_squares(5)


def test_r1_elemento_nao_numerico_levanta_type_error():
    # "a" ** 2 não é suportado
    with pytest.raises(TypeError):
        sum_squares(["a"])


def test_r1_elemento_float_no_quadrado_retorna_float():
    resultado = sum_squares([1.5])
    assert resultado == pytest.approx(2.25)


def test_r1_elemento_float_no_cubo_retorna_float():
    lst = [0, 0, 0, 0, 2.0]  # índice 4 -> 8.0
    assert sum_squares(lst) == pytest.approx(8.0)
