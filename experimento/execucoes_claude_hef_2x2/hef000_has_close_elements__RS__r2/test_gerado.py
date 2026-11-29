import pytest
from alvo import has_close_elements


# ---------------------------------------------------------------------------
# R1 — Verifica se existe algum par de números com distância estritamente
# menor que o threshold. Retorna True se existir, False caso contrário.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_docstring_exemplo_sem_pares_proximos():
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_docstring_exemplo_com_par_proximo():
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


# Lista vazia: laço externo não executa -> False
def test_r1_lista_vazia_retorna_false():
    assert has_close_elements([], 1.0) is False


# Um único elemento: só existe o par (i, i), que é ignorado -> False
def test_r1_um_elemento_retorna_false():
    assert has_close_elements([5.0], 1.0) is False


# Dois elementos próximos -> True
def test_r1_dois_elementos_proximos_retorna_true():
    assert has_close_elements([1.0, 1.1], 0.5) is True


# Dois elementos distantes -> False
def test_r1_dois_elementos_distantes_retorna_false():
    assert has_close_elements([1.0, 10.0], 0.5) is False


# Ordem dos elementos não importa (distância é simétrica)
def test_r1_ordem_decrescente_tambem_detecta():
    assert has_close_elements([3.0, 1.0, 2.1], 0.2) is True


def test_r1_ordem_invertida_mesmo_resultado():
    assert has_close_elements([2.1, 1.0, 3.0], 0.2) is True


# Elementos iguais (distância 0) -> True para qualquer threshold > 0
def test_r1_elementos_duplicados_retorna_true():
    assert has_close_elements([2.0, 2.0], 0.1) is True


# Duplicatas com threshold igual a zero: 0 < 0 é falso -> False
def test_r1_duplicatas_com_threshold_zero_retorna_false():
    assert has_close_elements([2.0, 2.0], 0.0) is False


# Threshold negativo: nenhuma distância (>= 0) é menor -> False
def test_r1_threshold_negativo_retorna_false():
    assert has_close_elements([2.0, 2.0], -1.0) is False


# Threshold zero com elementos distintos -> False
def test_r1_threshold_zero_elementos_distintos_retorna_false():
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) is False


# Valor-limite: distância exatamente igual ao threshold -> False (comparação estrita <)
def test_r1_distancia_igual_ao_threshold_retorna_false():
    assert has_close_elements([1.0, 2.0], 1.0) is False


# Valor-limite: distância imediatamente abaixo do threshold -> True
def test_r1_distancia_logo_abaixo_do_threshold_retorna_true():
    assert has_close_elements([1.0, 2.0], 1.0 + 1e-9) is True


# Valor-limite: distância imediatamente acima do threshold -> False
def test_r1_distancia_logo_acima_do_threshold_retorna_false():
    assert has_close_elements([1.0, 2.0], 1.0 - 1e-9) is False


# Números negativos
def test_r1_numeros_negativos_proximos_retorna_true():
    assert has_close_elements([-3.0, -2.9, 5.0], 0.2) is True


def test_r1_numeros_negativos_distantes_retorna_false():
    assert has_close_elements([-3.0, -1.0, 5.0], 0.5) is False


# Par próximo no fim da lista (o retorno antecipado deve funcionar em qualquer posição)
def test_r1_par_proximo_no_final_da_lista_retorna_true():
    assert has_close_elements([1.0, 5.0, 9.0, 13.0, 13.05], 0.1) is True


# Par próximo no início da lista
def test_r1_par_proximo_no_inicio_da_lista_retorna_true():
    assert has_close_elements([1.0, 1.01, 9.0, 13.0], 0.1) is True


# Vários pares próximos: retorna True
def test_r1_multiplos_pares_proximos_retorna_true():
    assert has_close_elements([1.0, 1.05, 2.0, 2.05], 0.1) is True


# Números grandes
def test_r1_numeros_grandes_proximos_retorna_true():
    assert has_close_elements([1e9, 1e9 + 0.5], 1.0) is True


def test_r1_numeros_grandes_distantes_retorna_false():
    assert has_close_elements([1e9, 2e9], 1.0) is False


# Números fracionários muito pequenos
def test_r1_numeros_muito_pequenos_proximos_retorna_true():
    assert has_close_elements([0.0001, 0.0002], 0.001) is True


# Threshold muito grande: qualquer par é "próximo" -> True
def test_r1_threshold_grande_qualquer_par_retorna_true():
    assert has_close_elements([1.0, 100.0], 1000.0) is True


# Lista com todos os elementos distintos e espaçados -> False
def test_r1_todos_espacados_retorna_false():
    assert has_close_elements([0.0, 1.0, 2.0, 3.0, 4.0], 0.99) is False


# Retorno é sempre booleano
def test_r1_retorno_e_do_tipo_bool():
    assert isinstance(has_close_elements([1.0, 2.0], 0.5), bool)
    assert isinstance(has_close_elements([], 0.5), bool)
