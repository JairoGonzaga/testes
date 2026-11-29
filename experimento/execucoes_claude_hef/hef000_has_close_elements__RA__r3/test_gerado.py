import pytest
from alvo import has_close_elements


# ---------------------------------------------------------------------------
# R1 - Detecta se existe algum par de números com distância estritamente
#      menor que o threshold.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_false():
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_true():
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_lista_vazia_retorna_false():
    assert has_close_elements([], 1.0) is False


def test_r1_um_unico_elemento_retorna_false():
    # Sem pares possíveis (idx != idx2 nunca ocorre)
    assert has_close_elements([5.0], 10.0) is False


def test_r1_dois_elementos_proximos_true():
    assert has_close_elements([1.0, 1.4], 0.5) is True


def test_r1_dois_elementos_distantes_false():
    assert has_close_elements([1.0, 3.0], 0.5) is False


# ---------------------------------------------------------------------------
# R1 - Comparação estrita (<): distância igual ao threshold NÃO é "próxima".
# ---------------------------------------------------------------------------

def test_r1_limite_distancia_igual_threshold_retorna_false():
    # distância = 0.5, threshold = 0.5 -> 0.5 < 0.5 é False
    assert has_close_elements([1.0, 1.5], 0.5) is False


def test_r1_limite_distancia_um_pouco_menor_que_threshold_retorna_true():
    assert has_close_elements([1.0, 1.4999], 0.5) is True


def test_r1_limite_distancia_um_pouco_maior_que_threshold_retorna_false():
    assert has_close_elements([1.0, 1.5001], 0.5) is False


# ---------------------------------------------------------------------------
# R1 - Threshold zero ou negativo: nenhuma distância (>= 0) é < threshold.
# ---------------------------------------------------------------------------

def test_r1_threshold_zero_retorna_false_mesmo_com_duplicatas():
    # distância 0.0 não é < 0.0
    assert has_close_elements([1.0, 1.0], 0.0) is False


def test_r1_threshold_negativo_retorna_false():
    assert has_close_elements([1.0, 1.0, 2.0], -1.0) is False


def test_r1_threshold_zero_com_lista_distinta_retorna_false():
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) is False


# ---------------------------------------------------------------------------
# R1 - Elementos duplicados (distância 0) são sempre "próximos" quando
#      threshold > 0.
# ---------------------------------------------------------------------------

def test_r1_duplicatas_com_threshold_positivo_retorna_true():
    assert has_close_elements([2.0, 2.0], 0.1) is True


def test_r1_duplicatas_nao_adjacentes_retorna_true():
    assert has_close_elements([1.0, 5.0, 9.0, 1.0], 0.1) is True


# ---------------------------------------------------------------------------
# R1 - A verificação percorre todos os pares: o par próximo pode estar em
#      qualquer posição (início, meio, fim, não adjacente).
# ---------------------------------------------------------------------------

def test_r1_par_proximo_no_inicio_retorna_true():
    assert has_close_elements([1.0, 1.1, 10.0, 20.0], 0.5) is True


def test_r1_par_proximo_no_fim_retorna_true():
    assert has_close_elements([1.0, 10.0, 20.0, 20.1], 0.5) is True


def test_r1_par_proximo_nao_adjacente_retorna_true():
    assert has_close_elements([1.0, 10.0, 20.0, 1.2], 0.5) is True


def test_r1_par_proximo_com_ordem_decrescente_retorna_true():
    assert has_close_elements([9.0, 5.0, 2.0, 2.2], 0.5) is True


def test_r1_lista_ordenada_sem_proximos_retorna_false():
    assert has_close_elements([1.0, 2.0, 3.0, 4.0, 5.0], 0.5) is False


# ---------------------------------------------------------------------------
# R1 - Valores negativos e de ponto flutuante.
# ---------------------------------------------------------------------------

def test_r1_numeros_negativos_proximos_retorna_true():
    assert has_close_elements([-3.0, -2.9, 5.0], 0.2) is True


def test_r1_numeros_negativos_distantes_retorna_false():
    assert has_close_elements([-3.0, -1.0, 5.0], 0.5) is False


def test_r1_par_proximo_cruzando_zero_retorna_true():
    assert has_close_elements([-0.1, 0.1, 10.0], 0.5) is True


def test_r1_floats_pequenos_retorna_true():
    assert has_close_elements([0.001, 0.002], 0.01) is True


def test_r1_floats_grandes_retorna_false():
    assert has_close_elements([1e6, 2e6], 1.0) is False


# ---------------------------------------------------------------------------
# R1 - Inteiros são aceitos (Python trata int como numérico compatível).
# ---------------------------------------------------------------------------

def test_r1_inteiros_proximos_retorna_true():
    assert has_close_elements([1, 2, 10], 1.5) is True


def test_r1_inteiros_distantes_retorna_false():
    assert has_close_elements([1, 5, 10], 2) is False


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: o código não faz validação explícita, então
#      tipos incompatíveis levantam exceções nativas do Python.
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements(None, 0.5)


def test_r1_threshold_none_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements([1.0, "2.0"], 0.5)
