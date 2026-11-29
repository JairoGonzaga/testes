import pytest

from alvo import below_threshold


# ---------------------------------------------------------------------------
# R1 — Retorna True se todos os números da lista forem menores que t.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_todos_abaixo_retorna_true():
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_um_acima_retorna_false():
    assert below_threshold([1, 20, 4, 10], 5) is False


# Caminho: laço percorre todos os elementos sem encontrar e >= t -> return True
def test_r1_todos_estritamente_menores_retorna_true():
    assert below_threshold([1, 2, 3], 4) is True


# Caminho: lista vazia -> laço não executa -> return True
def test_r1_lista_vazia_retorna_true():
    assert below_threshold([], 10) is True


def test_r1_lista_vazia_com_threshold_negativo_retorna_true():
    assert below_threshold([], -5) is True


# Caminho: primeiro elemento já é >= t -> return False imediatamente
def test_r1_primeiro_elemento_igual_ou_maior_retorna_false():
    assert below_threshold([10, 1, 2], 10) is False
    assert below_threshold([11, 1, 2], 10) is False


# Caminho: último elemento é >= t -> return False após percorrer a lista
def test_r1_ultimo_elemento_igual_ao_threshold_retorna_false():
    assert below_threshold([1, 2, 10], 10) is False


def test_r1_ultimo_elemento_maior_que_threshold_retorna_false():
    assert below_threshold([1, 2, 50], 10) is False


# Caminho: elemento do meio >= t -> return False
def test_r1_elemento_intermediario_igual_ao_threshold_retorna_false():
    assert below_threshold([1, 5, 2], 5) is False


def test_r1_elemento_intermediario_maior_que_threshold_retorna_false():
    assert below_threshold([1, 9, 2], 5) is False


# Valores-limite da comparação `e >= t`
def test_r1_limite_elemento_um_abaixo_do_threshold_retorna_true():
    assert below_threshold([4], 5) is True


def test_r1_limite_elemento_exatamente_no_threshold_retorna_false():
    assert below_threshold([5], 5) is False


def test_r1_limite_elemento_um_acima_do_threshold_retorna_false():
    assert below_threshold([6], 5) is False


# Threshold negativo e elementos negativos
def test_r1_elementos_negativos_abaixo_de_threshold_negativo():
    assert below_threshold([-10, -8], -5) is True


def test_r1_elemento_negativo_igual_threshold_negativo_retorna_false():
    assert below_threshold([-10, -5], -5) is False


def test_r1_elemento_negativo_acima_de_threshold_negativo_retorna_false():
    assert below_threshold([-10, -3], -5) is False


def test_r1_threshold_zero_com_elementos_negativos_retorna_true():
    assert below_threshold([-1, -2, -3], 0) is True


def test_r1_threshold_zero_com_zero_na_lista_retorna_false():
    assert below_threshold([0, -1], 0) is False


# Elementos repetidos
def test_r1_elementos_repetidos_abaixo_retorna_true():
    assert below_threshold([3, 3, 3], 4) is True


def test_r1_elementos_repetidos_com_um_igual_retorna_false():
    assert below_threshold([3, 4, 3], 4) is False


# Lista com um único elemento
def test_r1_lista_unitaria_abaixo_retorna_true():
    assert below_threshold([0], 1) is True


def test_r1_lista_unitaria_igual_retorna_false():
    assert below_threshold([1], 1) is False


# Tipos de retorno: o código retorna bool literal
def test_r1_retorno_e_booleano_quando_true():
    assert type(below_threshold([1], 2)) is bool


def test_r1_retorno_e_booleano_quando_false():
    assert type(below_threshold([3], 2)) is bool


# Entradas inválidas: o código não valida tipos. Com a comparação `e >= t`,
# tipos incompatíveis levantam TypeError ao comparar.
def test_r1_entrada_invalida_threshold_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        below_threshold([1, 2], "10")


def test_r1_entrada_invalida_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        below_threshold([1, "x", 3], 10)


def test_r1_entrada_invalida_lista_com_none_levanta_type_error():
    with pytest.raises(TypeError):
        below_threshold([1, None], 10)


def test_r1_entrada_invalida_threshold_none_levanta_type_error():
    with pytest.raises(TypeError):
        below_threshold([1, 2], None)


# Entrada inválida: lista None -> iteração falha com TypeError
def test_r1_entrada_invalida_lista_none_levanta_type_error():
    with pytest.raises(TypeError):
        below_threshold(None, 10)


# Floats são aceitos pela comparação (comportamento atual)
def test_r1_floats_abaixo_do_threshold_retorna_true():
    assert below_threshold([1.5, 2.5], 3.0) is True


def test_r1_float_igual_ao_threshold_retorna_false():
    assert below_threshold([3.0], 3.0) is False
