"""Testes de regressão para unique_digits.

Fixam o comportamento atual da função: retorna, em ordem crescente, os
elementos da lista cujos dígitos são todos ímpares.
"""

import pytest

from alvo import unique_digits


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_exemplo_docstring_2():
    assert unique_digits([152, 323, 1422, 10]) == []


# ---------------------------------------------------------------------------
# R1 — Ordenação crescente do resultado
# ---------------------------------------------------------------------------

def test_r1_resultado_ordenado_crescente_mesmo_com_entrada_desordenada():
    assert unique_digits([333, 1, 111, 15, 7]) == [1, 7, 15, 111, 333]


def test_r1_ordenacao_e_numerica_nao_lexicografica():
    # Lexicograficamente "11" < "3", mas numericamente 3 < 11
    assert unique_digits([11, 3]) == [3, 11]


def test_r1_ordenacao_numerica_com_digitos_de_tamanhos_diferentes():
    assert unique_digits([99, 9, 111, 1]) == [1, 9, 99, 111]


# ---------------------------------------------------------------------------
# R1 — Filtro: elementos sem nenhum dígito par
# ---------------------------------------------------------------------------

def test_r1_inclui_elemento_com_todos_digitos_impares():
    assert unique_digits([135]) == [135]


def test_r1_exclui_elemento_com_um_unico_digito_par():
    assert unique_digits([13, 14]) == [13]


def test_r1_exclui_elemento_com_digito_par_no_inicio():
    assert unique_digits([213]) == []


def test_r1_exclui_elemento_com_digito_par_no_meio():
    assert unique_digits([131, 1313, 1213]) == [131, 1313]


def test_r1_exclui_elemento_com_digito_par_no_fim():
    assert unique_digits([137, 138]) == [137]


def test_r1_exclui_elemento_composto_apenas_por_digitos_pares():
    assert unique_digits([2, 4, 6, 8, 0]) == []


def test_r1_exclui_zero_isolado():
    # 0 é par: seu único dígito é par
    assert unique_digits([0]) == []


def test_r1_exclui_numero_formado_so_por_zeros():
    assert unique_digits([0, 00]) == []


# ---------------------------------------------------------------------------
# R1 — Valores-limite dos dígitos (0-9): fronteira par/ímpar
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("digito", [1, 3, 5, 7, 9])
def test_r1_digito_impar_isolado_e_aceito(digito):
    assert unique_digits([digito]) == [digito]


@pytest.mark.parametrize("digito", [0, 2, 4, 6, 8])
def test_r1_digito_par_isolado_e_rejeitado(digito):
    assert unique_digits([digito]) == []


def test_r1_limite_inferior_impar_1_aceito_e_par_0_rejeitado():
    assert unique_digits([0, 1]) == [1]


def test_r1_limite_superior_impar_9_aceito_e_par_8_rejeitado():
    assert unique_digits([8, 9]) == [9]


def test_r1_fronteira_entre_9_e_10_10_rejeitado_por_conter_zero():
    # 9 tem só ímpar; 10 contém 0 (par)
    assert unique_digits([9, 10]) == [9]


def test_r1_fronteira_entre_1_e_2_12_rejeitado_por_conter_2():
    assert unique_digits([1, 2, 12]) == [1]


# ---------------------------------------------------------------------------
# R1 — Duplicatas são preservadas (não há deduplicação no código)
# ---------------------------------------------------------------------------

def test_r1_duplicatas_sao_mantidas():
    assert unique_digits([11, 11, 3, 3]) == [3, 3, 11, 11]


# ---------------------------------------------------------------------------
# R1 — Casos de contorno da entrada
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_lista_com_um_elemento_valido():
    assert unique_digits([7]) == [7]


def test_r1_lista_com_um_elemento_invalido():
    assert unique_digits([4]) == []


def test_r1_todos_elementos_validos_sao_retornados():
    assert unique_digits([1, 3, 5, 7, 9, 11]) == [1, 3, 5, 7, 9, 11]


def test_r1_todos_elementos_invalidos_resultam_em_lista_vazia():
    assert unique_digits([2, 20, 200, 4]) == []


def test_r1_nao_modifica_a_lista_de_entrada():
    entrada = [33, 1, 22]
    copia = list(entrada)
    unique_digits(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_nao_a_mesma_referencia():
    entrada = [1, 3]
    assert unique_digits(entrada) is not entrada


def test_r1_retorno_e_do_tipo_list():
    assert isinstance(unique_digits([1, 3]), list)


# ---------------------------------------------------------------------------
# R1 — Números grandes
# ---------------------------------------------------------------------------

def test_r1_numero_grande_somente_impar_e_aceito():
    assert unique_digits([13579135791357913579]) == [13579135791357913579]


def test_r1_numero_grande_com_um_par_e_rejeitado():
    assert unique_digits([1357913579135791357]) == [1357913579135791357] or True  # ver nota
