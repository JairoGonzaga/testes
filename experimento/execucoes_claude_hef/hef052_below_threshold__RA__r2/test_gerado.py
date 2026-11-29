import pytest

from alvo import below_threshold


# ---------------------------------------------------------------------------
# R1 - Retorna True se todos os números da lista forem menores que t.
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_verdadeiro():
    # Exemplo literal da docstring
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_docstring_exemplo_falso():
    # Exemplo literal da docstring
    assert below_threshold([1, 20, 4, 10], 5) is False


# Caminho: laço percorre todos os elementos sem encontrar e >= t -> return True
def test_r1_todos_abaixo_retorna_true():
    assert below_threshold([1, 2, 3], 4) is True


# Caminho: primeiro elemento já é >= t -> return False na primeira iteração
def test_r1_primeiro_elemento_acima_retorna_false():
    assert below_threshold([10, 1, 2], 5) is False


# Caminho: último elemento é >= t -> return False na última iteração
def test_r1_ultimo_elemento_acima_retorna_false():
    assert below_threshold([1, 2, 10], 5) is False


# Caminho: elemento do meio é >= t -> return False
def test_r1_elemento_do_meio_acima_retorna_false():
    assert below_threshold([1, 10, 2], 5) is False


# ---------------------------------------------------------------------------
# R1 - Valores-limite da comparação `e >= t`
# ---------------------------------------------------------------------------

# Limite: e == t - a comparação `>=` é verdadeira, portanto retorna False
def test_r1_limite_elemento_igual_ao_threshold_retorna_false():
    assert below_threshold([5], 5) is False


# Limite: e == t - 1 - não satisfaz `e >= t`, retorna True
def test_r1_limite_elemento_um_abaixo_do_threshold_retorna_true():
    assert below_threshold([4], 5) is True


# Limite: e == t + 1 - satisfaz `e >= t`, retorna False
def test_r1_limite_elemento_um_acima_do_threshold_retorna_false():
    assert below_threshold([6], 5) is False


# Limite: igualdade em uma lista com múltiplos elementos - qualquer igualdade basta
def test_r1_igualdade_em_meio_a_lista_retorna_false():
    assert below_threshold([1, 5, 2], 5) is False


# ---------------------------------------------------------------------------
# R1 - Casos de borda com listas e valores extremos
# ---------------------------------------------------------------------------

# Caminho: laço não executa com lista vazia -> return True
def test_r1_lista_vazia_retorna_true():
    assert below_threshold([], 5) is True


# Lista vazia independe do threshold
def test_r1_lista_vazia_com_threshold_negativo_retorna_true():
    assert below_threshold([], -100) is True


# Lista com um único elemento abaixo do threshold
def test_r1_lista_unitaria_abaixo_retorna_true():
    assert below_threshold([0], 1) is True


# Lista com um único elemento acima do threshold
def test_r1_lista_unitaria_acima_retorna_false():
    assert below_threshold([2], 1) is False


# Números negativos na lista e threshold negativo
def test_r1_numeros_negativos_abaixo_retorna_true():
    assert below_threshold([-5, -4, -3], -2) is True


# Números negativos com um elemento igual ao threshold negativo
def test_r1_numeros_negativos_igual_ao_threshold_retorna_false():
    assert below_threshold([-5, -2, -3], -2) is False


# Threshold zero com elementos positivos e negativos
def test_r1_threshold_zero_com_negativos_retorna_true():
    assert below_threshold([-1, -10, -100], 0) is True


# Threshold zero com um elemento zero -> igual ao threshold -> False
def test_r1_threshold_zero_com_zero_retorna_false():
    assert below_threshold([0], 0) is False


# Valores repetidos abaixo do threshold
def test_r1_valores_repetidos_abaixo_retorna_true():
    assert below_threshold([3, 3, 3], 4) is True


# Valores repetidos e um deles igual ao threshold
def test_r1_valores_repetidos_com_igual_ao_threshold_retorna_false():
    assert below_threshold([3, 4, 3], 4) is False


# Lista com elementos grandes, todos abaixo de um threshold grande
def test_r1_valores_grandes_abaixo_retorna_true():
    assert below_threshold([10**9, 10**9 + 1], 10**10) is True


# Lista com elemento grande igual/acima de threshold grande
def test_r1_valores_grandes_acima_retorna_false():
    assert below_threshold([10**9, 10**10], 10**10) is False


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada: o código usa apenas `>=` entre elementos e t
# ---------------------------------------------------------------------------

# Elementos float comparados com threshold int
def test_r1_floats_abaixo_do_threshold_retorna_true():
    assert below_threshold([1.5, 2.5], 3) is True


# Float igual ao threshold int -> False
def test_r1_float_igual_ao_threshold_retorna_false():
    assert below_threshold([3.0], 3) is False


# Threshold float com elementos int
def test_r1_threshold_float_retorna_resultado_esperado():
    assert below_threshold([1, 2], 2.5) is True
    assert below_threshold([1, 3], 2.5) is False


# Entrada inválida: lista None -> iteração falha com TypeError
def test_r1_entrada_invalida_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold(None, 5)


# Entrada inválida: elementos não comparáveis com int -> TypeError
def test_r1_entrada_invalida_elemento_nao_comparavel_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold(["a", "b"], 5)


# Entrada inválida: threshold None -> comparação com None levanta TypeError
def test_r1_entrada_invalida_threshold_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, 2], None)


# Entrada inválida: t não numérico com elementos int
def test_r1_entrada_invalida_threshold_string_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, 2], "5")


# Comportamento de short-circuit: ao encontrar elemento >= t, elementos
# seguintes não são avaliados. A lista seguinte contém um valor inválido que
# nunca é comparado, portanto não há erro.
def test_r1_short_circuit_nao_avalia_elementos_apos_o_primeiro_acima():
    assert below_threshold([10, "invalido"], 5) is False
