import pytest
from alvo import has_close_elements


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_sem_pares_proximos():
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_docstring_exemplo_com_par_proximo():
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


# ---------------------------------------------------------------------------
# R1 - Caminho: lista vazia (laços não executam, retorno False)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_false():
    assert has_close_elements([], 0.5) is False


# ---------------------------------------------------------------------------
# R1 - Caminho: lista com um único elemento (só idx == idx2, retorno False)
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_elemento_retorna_false():
    assert has_close_elements([1.0], 0.5) is False


def test_r1_lista_com_um_elemento_threshold_grande_retorna_false():
    assert has_close_elements([42.0], 1000.0) is False


# ---------------------------------------------------------------------------
# R1 - Caminho: duas posições distintas com valores idênticos
# (distância 0 < threshold positivo -> True)
# ---------------------------------------------------------------------------

def test_r1_valores_identicos_com_threshold_positivo_retorna_true():
    assert has_close_elements([2.0, 2.0], 0.1) is True


def test_r1_valores_identicos_mesmo_com_threshold_pequeno_retorna_true():
    assert has_close_elements([5.5, 5.5, 9.0], 1e-9) is True


# ---------------------------------------------------------------------------
# R1 - Valores-limite de `distance < threshold` (comparação estrita)
# ---------------------------------------------------------------------------

def test_r1_distancia_igual_ao_threshold_retorna_false():
    # distance == threshold -> comparação estrita não dispara
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_distancia_logo_abaixo_do_threshold_retorna_true():
    assert has_close_elements([1.0, 1.9], 1.0) is True


def test_r1_distancia_logo_acima_do_threshold_retorna_false():
    assert has_close_elements([1.0, 2.1], 1.0) is False


def test_r1_distancia_exatamente_igual_threshold_com_floats_exatos():
    # 0.5 - 0.0 == 0.5 exatamente em ponto flutuante
    assert has_close_elements([0.0, 0.5], 0.5) is False


def test_r1_distancia_um_ulp_abaixo_do_threshold_retorna_true():
    eps = 1e-12
    assert has_close_elements([1.0, 1.0 + eps], 2 * eps) is True


# ---------------------------------------------------------------------------
# R1 - Threshold zero e negativo (nenhuma distância < threshold possível)
# ---------------------------------------------------------------------------

def test_r1_threshold_zero_com_valores_distintos_retorna_false():
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) is False


def test_r1_threshold_zero_com_valores_identicos_retorna_false():
    # distance 0 não é < 0
    assert has_close_elements([2.0, 2.0], 0.0) is False


def test_r1_threshold_negativo_retorna_false():
    assert has_close_elements([1.0, 1.0], -1.0) is False


def test_r1_threshold_negativo_com_valores_distintos_retorna_false():
    assert has_close_elements([1.0, 3.0], -0.5) is False


# ---------------------------------------------------------------------------
# R1 - Ordem dos elementos não altera o resultado (par pode estar em qualquer posição)
# ---------------------------------------------------------------------------

def test_r1_par_proximo_no_inicio_da_lista_retorna_true():
    assert has_close_elements([1.0, 1.05, 10.0, 20.0], 0.1) is True


def test_r1_par_proximo_no_fim_da_lista_retorna_true():
    assert has_close_elements([10.0, 20.0, 1.0, 1.05], 0.1) is True


def test_r1_par_proximo_invertido_retorna_true():
    assert has_close_elements([1.05, 1.0], 0.1) is True


def test_r1_par_proximo_com_elementos_intermediarios_retorna_true():
    assert has_close_elements([1.0, 50.0, 99.0, 1.02], 0.05) is True


# ---------------------------------------------------------------------------
# R1 - Valores negativos e misturados
# ---------------------------------------------------------------------------

def test_r1_valores_negativos_proximos_retorna_true():
    assert has_close_elements([-3.0, -2.9, -10.0], 0.2) is True


def test_r1_valores_negativos_distantes_retorna_false():
    assert has_close_elements([-3.0, -1.0, -10.0], 0.5) is False


def test_r1_cruzando_zero_proximos_retorna_true():
    assert has_close_elements([-0.05, 0.05], 0.2) is True


def test_r1_cruzando_zero_distantes_retorna_false():
    assert has_close_elements([-1.0, 1.0], 0.5) is False


# ---------------------------------------------------------------------------
# R1 - Números grandes e pequenos
# ---------------------------------------------------------------------------

def test_r1_valores_muito_grandes_proximos_retorna_true():
    assert has_close_elements([1e12, 1e12 + 1.0], 2.0) is True


def test_r1_valores_muito_pequenos_proximos_retorna_true():
    assert has_close_elements([1e-12, 2e-12], 2e-12) is True


def test_r1_valores_muito_pequenos_distantes_retorna_false():
    assert has_close_elements([1e-12, 1e-6], 1e-9) is False


# ---------------------------------------------------------------------------
# R1 - Inteiros aceitos pelo código (abs e subtração funcionam com int)
# ---------------------------------------------------------------------------

def test_r1_inteiros_proximos_retorna_true():
    assert has_close_elements([1, 2, 10], 1.5) is True


def test_r1_inteiros_distantes_retorna_false():
    assert has_close_elements([1, 5, 10], 2) is False


def test_r1_inteiros_com_threshold_inteiro_limite_retorna_false():
    assert has_close_elements([1, 3], 2) is False


# ---------------------------------------------------------------------------
# R1 - Múltiplos pares; basta um par dentro do threshold
# ---------------------------------------------------------------------------

def test_r1_varios_pares_distantes_exceto_um_retorna_true():
    assert has_close_elements([1.0, 4.0, 7.0, 7.2, 10.0], 0.5) is True


def test_r1_todos_pares_distantes_retorna_false():
    assert has_close_elements([1.0, 4.0, 7.0, 10.0], 2.5) is False


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: o código não valida tipos; comportamento atual
# ---------------------------------------------------------------------------

def test_r1_lista_none_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements(None, 0.5)


def test_r1_threshold_none_com_lista_de_um_elemento_retorna_false():
    # Com um único elemento o laço interno nunca compara distância,
    # logo threshold não é usado e nenhum erro ocorre.
    assert has_close_elements([1.0], None) is False


def test_r1_threshold_none_com_dois_elementos_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements([1.0, "a"], 0.5)


def test_r1_threshold_string_com_dois_elementos_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], "0.5")


def test_r1_lista_com_none_elemento_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements([1.0, None], 0.5)
