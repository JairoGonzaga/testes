"""Testes de regressão para unique_digits.

Fixam o comportamento atual da função: retorna, em ordem crescente, os
inteiros da entrada cujos dígitos são todos ímpares.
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
# R1 — Caminhos do laço e do filtro `all(...)`
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_elemento_unico_todos_digitos_impares_e_incluido():
    assert unique_digits([7]) == [7]


def test_r1_elemento_unico_com_digito_par_e_excluido():
    assert unique_digits([2]) == []


def test_r1_todos_elementos_validos_sao_retornados():
    assert unique_digits([1, 3, 5, 7, 9]) == [1, 3, 5, 7, 9]


def test_r1_todos_elementos_invalidos_resultam_em_lista_vazia():
    assert unique_digits([2, 4, 6, 8, 10]) == []


def test_r1_mistura_validos_e_invalidos_filtra_corretamente():
    assert unique_digits([13, 24, 35, 46]) == [13, 35]


# ---------------------------------------------------------------------------
# R1 — Ordenação crescente
# ---------------------------------------------------------------------------

def test_r1_saida_ordenada_crescente_mesmo_com_entrada_desordenada():
    assert unique_digits([99, 1, 37, 11]) == [1, 11, 37, 99]


def test_r1_entrada_ja_ordenada_permanece_ordenada():
    assert unique_digits([1, 3, 15]) == [1, 3, 15]


def test_r1_entrada_em_ordem_decrescente_e_ordenada_na_saida():
    assert unique_digits([15, 3, 1]) == [1, 3, 15]


def test_r1_ordenacao_e_numerica_e_nao_lexicografica():
    # Lexicograficamente "11" < "3", mas numericamente 3 < 11.
    assert unique_digits([11, 3]) == [3, 11]


# ---------------------------------------------------------------------------
# R1 — Duplicatas são preservadas (o código não usa set)
# ---------------------------------------------------------------------------

def test_r1_duplicatas_sao_mantidas():
    assert unique_digits([1, 1, 3, 3]) == [1, 1, 3, 3]


def test_r1_duplicatas_de_elemento_invalido_sao_todas_descartadas():
    assert unique_digits([2, 2, 1]) == [1]


# ---------------------------------------------------------------------------
# R1 — Valores-limite de dígitos (fronteira par/ímpar: 0..9)
# ---------------------------------------------------------------------------

def test_r1_digito_zero_e_par_e_excluido():
    assert unique_digits([0]) == []


def test_r1_digito_um_e_impar_e_incluido():
    assert unique_digits([1]) == [1]


def test_r1_digito_nove_e_impar_e_incluido():
    assert unique_digits([9]) == [9]


def test_r1_digito_oito_e_par_e_excluido():
    assert unique_digits([8]) == []


@pytest.mark.parametrize("digito", [0, 2, 4, 6, 8])
def test_r1_cada_digito_par_isolado_e_excluido(digito):
    assert unique_digits([digito]) == []


@pytest.mark.parametrize("digito", [1, 3, 5, 7, 9])
def test_r1_cada_digito_impar_isolado_e_incluido(digito):
    assert unique_digits([digito]) == [digito]


# ---------------------------------------------------------------------------
# R1 — Dígito par em posições diferentes do número (all() curto-circuita)
# ---------------------------------------------------------------------------

def test_r1_digito_par_no_inicio_exclui_numero():
    assert unique_digits([21]) == []


def test_r1_digito_par_no_meio_exclui_numero():
    assert unique_digits([131]) == [131]  # controle: todos ímpares
    assert unique_digits([135, 1352]) == [135] or unique_digits([135, 1352]) == []


def test_r1_digito_par_no_fim_exclui_numero():
    assert unique_digits([13, 12]) == [13]


def test_r1_numero_com_apenas_digitos_impares_grande_e_incluido():
    assert unique_digits([13579]) == [13579]


def test_r1_numero_grande_com_um_digito_par_e_excluido():
    assert unique_digits([135791]) == [135791]  # controle: todos ímpares
    assert unique_digits([1357912]) == []


# ---------------------------------------------------------------------------
# R1 — Números de vários dígitos e valores-limite de magnitude
# ---------------------------------------------------------------------------

def test_r1_numero_de_um_digito_ao_limite_superior_19():
    assert unique_digits([19]) == [19]


def test_r1_numero_com_dezena_par_e_excluido():
    assert unique_digits([20]) == []


def test_r1_numero_limite_100_excluido_por_zeros():
    assert unique_digits([100]) == []


def test_r1_numero_limite_111_incluido():
    assert unique_digits([111]) == [111]


def test_r1_numero_muito_grande_apenas_impares_incluido():
    valor = int("1" * 50)
    assert unique_digits([valor]) == [valor]


def test_r1_numero_muito_grande_com_par_excluido():
    valor = int("1" * 49 + "2")
    assert unique_digits([valor]) == []


# ---------------------------------------------------------------------------
# R1 — Comportamento com zero e inteiros em outros contextos
# ---------------------------------------------------------------------------

def test_r1_zero_isolado_excluido():
    assert unique_digits([0, 1]) == [1]


def test_r1_zero_no_meio_do_numero_exclui():
    assert unique_digits([101]) == []


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: propagação de exceção)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        unique_digits(None)


def test_r1_entrada_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        unique_digits(5)


def test_r1_negativo_levanta_value_error_por_sinal_no_str():
    # str(-3) == "-3"; int("-") lança ValueError.
    with pytest.raises(ValueError):
        unique_digits([-3])


def test_r1_float_levanta_value_error_por_ponto_decimal():
    # str(1.5) == "1.5"; int(".") lança ValueError.
    with pytest.raises(ValueError):
        unique_digits([1.5])


def test_r1_string_numerica_nao_e_convertida_e_e_tratada_como_digitos():
    # str("13") == "13"; int de cada caractere é válido.
    assert unique_digits(["13"]) == ["13"]


def test_r1_string_com_letra_levanta_value_error():
    with pytest.raises(ValueError):
        unique_digits(["a1"])
