import pytest
from alvo import has_close_elements


# ---------------------------------------------------------------------------
# R1 — Verifica se existe algum par de números com distância estritamente
# menor que o threshold. Retorna True se existir, False caso contrário.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_docstring_exemplo_false():
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_docstring_exemplo_true():
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


# Caminho: lista vazia — laço externo não executa, retorna False
def test_r1_lista_vazia_retorna_false():
    assert has_close_elements([], 1.0) is False


# Caminho: lista com um único elemento — só existe o par (i, i), ignorado por idx != idx2
def test_r1_um_elemento_retorna_false():
    assert has_close_elements([5.0], 10.0) is False


# Caminho: lista com dois elementos, distância menor que threshold
def test_r1_dois_elementos_proximos_retorna_true():
    assert has_close_elements([1.0, 1.1], 0.5) is True


# Caminho: lista com dois elementos, distância maior que threshold
def test_r1_dois_elementos_distantes_retorna_false():
    assert has_close_elements([1.0, 2.0], 0.5) is False


# Valor-limite: distância exatamente igual ao threshold — comparação é estrita (<),
# logo deve retornar False
def test_r1_distancia_igual_ao_threshold_retorna_false():
    assert has_close_elements([1.0, 2.0], 1.0) is False


# Valor-limite: distância um pouco menor que o threshold — True
def test_r1_distancia_logo_abaixo_do_threshold_retorna_true():
    assert has_close_elements([1.0, 2.0], 1.0 + 1e-9) is True


# Valor-limite: distância um pouco maior que o threshold — False
def test_r1_distancia_logo_acima_do_threshold_retorna_false():
    assert has_close_elements([1.0, 2.0], 1.0 - 1e-9) is False


# Caminho: elementos iguais (distância 0) com threshold positivo — True
def test_r1_elementos_duplicados_retornam_true():
    assert has_close_elements([2.5, 2.5], 0.1) is True


# Caminho: elementos iguais com threshold zero — 0 < 0 é falso, retorna False
def test_r1_elementos_duplicados_threshold_zero_retorna_false():
    assert has_close_elements([2.5, 2.5], 0.0) is False


# Caminho: threshold zero com elementos distintos — False
def test_r1_threshold_zero_elementos_distintos_retorna_false():
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) is False


# Caminho: threshold negativo — abs() nunca é negativo, nenhuma distância < threshold
def test_r1_threshold_negativo_retorna_false():
    assert has_close_elements([1.0, 1.0], -1.0) is False


# Caminho: o par próximo está no final da lista — garante que o laço varre tudo
def test_r1_par_proximo_no_fim_da_lista_retorna_true():
    assert has_close_elements([1.0, 10.0, 20.0, 30.0, 30.05], 0.1) is True


# Caminho: o par próximo está no início da lista
def test_r1_par_proximo_no_inicio_da_lista_retorna_true():
    assert has_close_elements([1.0, 1.05, 10.0, 20.0], 0.1) is True


# Caminho: nenhum par próximo em lista maior
def test_r1_lista_grande_sem_pares_proximos_retorna_false():
    assert has_close_elements([0.0, 1.0, 2.0, 3.0, 4.0, 5.0], 0.5) is False


# Caminho: ordem não importa — distância é simétrica (abs(a - b) == abs(b - a))


# Caminho: números negativos
def test_r1_numeros_negativos_retorna_true():
    assert has_close_elements([-3.0, -2.9, 5.0], 0.2) is True


def test_r1_numeros_negativos_retorna_false():
    assert has_close_elements([-3.0, -1.0, 5.0], 0.5) is False


# Caminho: mistura de positivos e negativos cruzando zero
def test_r1_cruzando_zero_retorna_true():
    assert has_close_elements([-0.05, 0.05], 0.2) is True


# Caminho: valores float fracionários
def test_r1_floats_fracionarios_retorna_true():
    assert has_close_elements([0.1, 0.2, 0.35], 0.16) is True


def test_r1_floats_fracionarios_retorna_false():
    assert has_close_elements([0.1, 0.2, 0.35], 0.1) is False


# Caminho: inteiros aceitos pela assinatura float (comportamento atual via abs/comparação)
def test_r1_inteiros_como_entrada_retorna_true():
    assert has_close_elements([1, 2, 3], 1.5) is True


def test_r1_inteiros_como_entrada_retorna_false():
    assert has_close_elements([1, 5, 9], 2) is False


# Caminho: retorno é sempre bool (is True / is False)
def test_r1_retorno_e_booleano_verdadeiro():
    resultado = has_close_elements([1.0, 1.01], 0.1)
    assert isinstance(resultado, bool)
    assert resultado is True


def test_r1_retorno_e_booleano_falso():
    resultado = has_close_elements([1.0, 9.0], 0.1)
    assert isinstance(resultado, bool)
    assert resultado is False


# Entradas inválidas: o código atual não valida tipos. Lista de None levanta TypeError
# ao calcular abs(None - x). Fixamos esse comportamento.
def test_r1_entrada_invalida_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        has_close_elements([1.0, None], 0.5)


# Entradas inválidas: threshold None levanta TypeError na comparação
def test_r1_threshold_none_levanta_typeerror():
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], None)


# Entradas inválidas: lista None levanta TypeError ao iterar
def test_r1_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        has_close_elements(None, 0.5)


# Entradas inválidas: elemento não numérico levanta TypeError
def test_r1_elemento_string_levanta_typeerror():
    with pytest.raises(TypeError):
        has_close_elements(["a", "b"], 0.5)
