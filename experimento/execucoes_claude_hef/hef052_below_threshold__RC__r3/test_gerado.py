import pytest

from alvo import below_threshold


# ---------------------------------------------------------------------------
# R1 — Retorna True somente se TODOS os elementos de l forem estritamente
# menores que t. Retorna False no primeiro elemento >= t.
# ---------------------------------------------------------------------------


# Exemplos da docstring


def test_r1_docstring_exemplo_verdadeiro():
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_docstring_exemplo_falso():
    assert below_threshold([1, 20, 4, 10], 5) is False


# Caminho: laço não executa (lista vazia) -> retorno True


def test_r1_lista_vazia_retorna_true():
    assert below_threshold([], 10) is True


def test_r1_lista_vazia_com_threshold_zero_retorna_true():
    assert below_threshold([], 0) is True


def test_r1_lista_vazia_com_threshold_negativo_retorna_true():
    assert below_threshold([], -5) is True


# Caminho: elemento único


def test_r1_elemento_unico_abaixo_retorna_true():
    assert below_threshold([3], 4) is True


def test_r1_elemento_unico_igual_ao_threshold_retorna_false():
    assert below_threshold([4], 4) is False


def test_r1_elemento_unico_acima_retorna_false():
    assert below_threshold([5], 4) is False


# Valores-limite do comparador (e >= t): e == t - 1, e == t, e == t + 1


def test_r1_limite_um_abaixo_de_t_retorna_true():
    assert below_threshold([9], 10) is True


def test_r1_limite_igual_a_t_retorna_false():
    assert below_threshold([10], 10) is False


def test_r1_limite_um_acima_de_t_retorna_false():
    assert below_threshold([11], 10) is False


# Valores-limite com o último elemento (laço percorre até o fim)


def test_r1_ultimo_elemento_igual_ao_threshold_retorna_false():
    assert below_threshold([1, 2, 3, 10], 10) is False


def test_r1_ultimo_elemento_um_abaixo_do_threshold_retorna_true():
    assert below_threshold([1, 2, 3, 9], 10) is True


# Falha no primeiro elemento (retorno antecipado)


def test_r1_primeiro_elemento_viola_retorna_false():
    assert below_threshold([10, 1, 2], 10) is False


def test_r1_primeiro_elemento_acima_retorna_false():
    assert below_threshold([100, 1, 2], 10) is False


# Violação no meio da lista


def test_r1_violacao_no_meio_retorna_false():
    assert below_threshold([1, 2, 50, 3, 4], 10) is False


# Todos abaixo com vários elementos


def test_r1_todos_abaixo_multiplos_elementos_retorna_true():
    assert below_threshold([1, 2, 3, 4, 5, 6, 7, 8, 9], 10) is True


# Elementos negativos e threshold negativo


def test_r1_negativos_abaixo_de_threshold_positivo_retorna_true():
    assert below_threshold([-5, -3, -1], 0) is True


def test_r1_negativo_igual_ao_threshold_negativo_retorna_false():
    assert below_threshold([-5], -5) is False


def test_r1_negativo_acima_do_threshold_negativo_retorna_false():
    assert below_threshold([-4], -5) is False


def test_r1_threshold_negativo_com_elementos_positivos_retorna_false():
    assert below_threshold([1, 2, 3], -1) is False


# Threshold zero


def test_r1_threshold_zero_com_zero_retorna_false():
    assert below_threshold([0], 0) is False


def test_r1_threshold_zero_com_negativo_retorna_true():
    assert below_threshold([-1], 0) is True


# Duplicados


def test_r1_duplicados_abaixo_retorna_true():
    assert below_threshold([2, 2, 2], 3) is True


def test_r1_duplicados_igual_ao_threshold_retorna_false():
    assert below_threshold([3, 3, 3], 3) is False


# Entradas com valores grandes


def test_r1_valores_grandes_abaixo_retorna_true():
    assert below_threshold([10**9, 10**9 - 1], 10**9 + 1) is True


def test_r1_valores_grandes_igual_ao_threshold_retorna_false():
    assert below_threshold([10**9], 10**9) is False


# Tipo de retorno: o código retorna booleanos literais


def test_r1_retorno_e_bool_true():
    assert type(below_threshold([1], 2)) is bool


def test_r1_retorno_e_bool_false():
    assert type(below_threshold([3], 2)) is bool


# Entradas com floats (o código usa apenas o operador >=, então aceita)


def test_r1_floats_abaixo_retorna_true():
    assert below_threshold([1.5, 2.5], 3) is True


def test_r1_float_igual_ao_threshold_inteiro_retorna_false():
    assert below_threshold([3.0], 3) is False


def test_r1_float_logo_abaixo_do_threshold_retorna_true():
    assert below_threshold([2.999], 3) is True


# Entradas inválidas: o código não valida tipos; com tipos incompatíveis
# a comparação levanta TypeError do próprio Python.


def test_r1_entrada_invalida_threshold_str_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, 2], "10")


def test_r1_entrada_invalida_elemento_str_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, "2"], 10)


def test_r1_entrada_invalida_elemento_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, None], 10)


def test_r1_entrada_invalida_threshold_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1], None)


def test_r1_entrada_invalida_l_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold(None, 10)


def test_r1_entrada_invalida_l_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold(5, 10)
