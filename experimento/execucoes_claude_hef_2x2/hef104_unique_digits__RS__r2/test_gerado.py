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
# R1 — Caminhos do laço e do all(...)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_um_unico_elemento_todos_digitos_impares_e_aceito():
    assert unique_digits([7]) == [7]


def test_r1_um_unico_elemento_com_digito_par_e_rejeitado():
    assert unique_digits([8]) == []


def test_r1_todos_elementos_validos():
    assert unique_digits([1, 3, 5, 7, 9, 11, 13]) == [1, 3, 5, 7, 9, 11, 13]


def test_r1_nenhum_elemento_valido():
    assert unique_digits([2, 4, 6, 8, 10, 20]) == []


def test_r1_mistura_validos_e_invalidos():
    assert unique_digits([2, 13, 4, 35, 6]) == [13, 35]


def test_r1_digito_par_no_inicio_do_numero_rejeita():
    assert unique_digits([21]) == []


def test_r1_digito_par_no_fim_do_numero_rejeita():
    assert unique_digits([13, 12]) == [13]


def test_r1_digito_par_no_meio_do_numero_rejeita():
    assert unique_digits([131, 153, 141]) == [131, 153]


def test_r1_all_com_primeiro_digito_par_nao_avalia_restante_resultado_correto():
    # 2 é par na primeira posição; o resultado deve ser rejeitado.
    assert unique_digits([2135]) == []


def test_r1_all_com_ultimo_digito_par_rejeita():
    assert unique_digits([1351, 1352]) == [1351]


# ---------------------------------------------------------------------------
# R1 — Valores-limite de dígitos (0..9)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("digito", [0, 2, 4, 6, 8])
def test_r1_cada_digito_par_isolado_rejeita(digito):
    assert unique_digits([digito]) == []


@pytest.mark.parametrize("digito", [1, 3, 5, 7, 9])
def test_r1_cada_digito_impar_isolado_aceito(digito):
    assert unique_digits([digito]) == [digito]


def test_r1_limite_inferior_zero_e_par_rejeita_mesmo_em_numero_longo():
    assert unique_digits([10, 100, 1000]) == []


def test_r1_limite_superior_nove_e_impar_aceito_em_numero_longo():
    assert unique_digits([99, 999, 9999]) == [99, 999, 9999]


def test_r1_limite_um_e_impar_aceito():
    assert unique_digits([1, 11, 111]) == [1, 11, 111]


def test_r1_limite_dois_e_par_rejeita():
    assert unique_digits([2, 22, 222]) == []


# ---------------------------------------------------------------------------
# R1 — Ordenação crescente
# ---------------------------------------------------------------------------

def test_r1_resultado_ordenado_crescente_mesmo_com_entrada_desordenada():
    assert unique_digits([33, 1, 15]) == [1, 15, 33]


def test_r1_ordenacao_considera_valor_numerico_nao_lexicografico():
    # Lexicograficamente "11" < "3", mas numericamente 3 < 11.
    assert unique_digits([11, 3]) == [3, 11]


def test_r1_ordenacao_com_numeros_de_tamanhos_diferentes():
    assert unique_digits([999, 1, 11, 111]) == [1, 11, 111, 999]


# ---------------------------------------------------------------------------
# R1 — Duplicatas e elementos repetidos
# ---------------------------------------------------------------------------

def test_r1_duplicatas_validas_sao_preservadas():
    assert unique_digits([3, 3, 3]) == [3, 3, 3]


def test_r1_duplicatas_invalidas_sao_removidas_por_rejeicao():
    assert unique_digits([2, 2, 2]) == []


def test_r1_duplicatas_mistas():
    assert unique_digits([1, 2, 1, 2]) == [1, 1]


# ---------------------------------------------------------------------------
# R1 — Números grandes e entradas de tipo específico
# ---------------------------------------------------------------------------

def test_r1_numero_muito_grande_todos_impares():
    grande = int("1" * 50)
    assert unique_digits([grande]) == [grande]


def test_r1_numero_muito_grande_com_um_par_rejeita():
    grande = int("1" * 49 + "2")
    assert unique_digits([grande]) == []


def test_r1_zero_isolado_rejeita():
    assert unique_digits([0]) == []


def test_r1_zero_com_impares_rejeita_o_zero_mantem_impares():
    assert unique_digits([0, 1, 10, 3]) == [1, 3]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        unique_digits(None)


def test_r1_entrada_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        unique_digits(5)


def test_r1_elemento_negativo_levanta_value_error_por_sinal():
    # str(-3) inclui '-', que int() não converte.
    with pytest.raises(ValueError):
        unique_digits([-3])


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        unique_digits([None])


def test_r1_string_como_elemento_levanta_value_error():
    with pytest.raises(ValueError):
        unique_digits(["abc"])


def test_r1_float_como_elemento_levanta_value_error_pelo_ponto():
    # str(1.5) == '1.5'; int('.') falha.
    with pytest.raises(ValueError):
        unique_digits([1.5])


def test_r1_entrada_tupla_e_aceita_e_retorna_lista():
    resultado = unique_digits((15, 33, 1422, 1))
    assert resultado == [1, 15, 33]
    assert isinstance(resultado, list)


def test_r1_entrada_nao_modifica_lista_original():
    original = [33, 2, 1]
    copia = list(original)
    unique_digits(original)
    assert original == copia
