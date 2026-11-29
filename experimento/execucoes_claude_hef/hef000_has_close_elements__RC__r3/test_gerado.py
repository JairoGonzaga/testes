import pytest
from alvo import has_close_elements


# R1 — Verifica se existe algum par de números com distância estritamente menor que o threshold.

# --- Exemplos da docstring ---

def test_r1_docstring_exemplo_sem_pares_proximos():
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_docstring_exemplo_com_par_proximo():
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


# --- Lista vazia e lista com um único elemento ---

def test_r1_lista_vazia_retorna_false():
    assert has_close_elements([], 0.5) is False


def test_r1_lista_com_um_elemento_retorna_false():
    assert has_close_elements([1.0], 0.5) is False


def test_r1_lista_com_um_elemento_threshold_grande_retorna_false():
    assert has_close_elements([1.0], 1000.0) is False


# --- Valores-limite do threshold (comparação estrita: distance < threshold) ---

def test_r1_distancia_igual_ao_threshold_retorna_false():
    # distance == threshold -> não é "menor que", logo False
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_distancia_um_pouco_menor_que_threshold_retorna_true():
    assert has_close_elements([1.0, 2.0], 1.0 + 1e-9) is True


def test_r1_distancia_um_pouco_maior_que_threshold_retorna_false():
    assert has_close_elements([1.0, 2.0], 1.0 - 1e-9) is False


def test_r1_threshold_zero_retorna_false():
    # nenhuma distância é estritamente menor que 0 (distância >= 0)
    assert has_close_elements([1.0, 1.0], 0.0) is False


def test_r1_threshold_zero_com_elementos_distintos_retorna_false():
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) is False


def test_r1_threshold_negativo_retorna_false():
    # distância nunca é negativa, logo nenhum par satisfaz distance < threshold
    assert has_close_elements([1.0, 1.0], -1.0) is False


# --- Elementos duplicados (mesmo valor em índices diferentes) ---

def test_r1_elementos_duplicados_retornam_true():
    # distance == 0.0 < threshold (qualquer threshold positivo)
    assert has_close_elements([1.0, 1.0], 0.5) is True


def test_r1_elementos_duplicados_threshold_pequeno_retorna_true():
    assert has_close_elements([3.14, 3.14], 1e-12) is True


def test_r1_elementos_duplicados_threshold_zero_retorna_false():
    assert has_close_elements([1.0, 1.0], 0.0) is False


# --- Pares em posições diferentes (ordem não importa) ---

def test_r1_par_proximo_no_inicio_da_lista():
    assert has_close_elements([1.0, 1.1, 5.0, 9.0], 0.2) is True


def test_r1_par_proximo_no_fim_da_lista():
    assert has_close_elements([1.0, 5.0, 9.0, 9.1], 0.2) is True


def test_r1_par_proximo_em_ordem_decrescente():
    assert has_close_elements([9.1, 5.0, 1.0, 9.0], 0.2) is True


def test_r1_par_proximo_nao_adjacente():
    # os elementos próximos (1.0 e 1.05) não estão adjacentes na lista
    assert has_close_elements([1.0, 4.0, 1.05, 8.0], 0.1) is True


def test_r1_par_proximo_elementos_nao_consecutivos_no_meio():
    assert has_close_elements([10.0, 20.0, 30.0, 20.05], 0.1) is True


# --- Distância calculada em módulo (valor absoluto) ---

def test_r1_distancia_usa_valor_absoluto_ordem_invertida():
    assert has_close_elements([2.0, 1.0], 1.5) is True


def test_r1_distancia_com_numeros_negativos():
    assert has_close_elements([-3.0, -3.2, 5.0], 0.5) is True


def test_r1_distancia_entre_negativo_e_positivo_longe_retorna_false():
    assert has_close_elements([-1.0, 1.0], 1.5) is False


def test_r1_distancia_entre_negativo_e_positivo_perto_do_zero_retorna_true():
    assert has_close_elements([-0.1, 0.1], 0.25) is True


# --- Todos os pares distantes (nenhum retorno True) ---

def test_r1_todos_pares_distantes_retorna_false():
    assert has_close_elements([0.0, 10.0, 20.0, 30.0, 40.0], 5.0) is False


def test_r1_lista_grande_sem_pares_proximos_retorna_false():
    numbers = [float(i * 10) for i in range(50)]
    assert has_close_elements(numbers, 5.0) is False


def test_r1_lista_grande_com_um_par_proximo_retorna_true():
    numbers = [float(i * 10) for i in range(50)]
    numbers.append(numbers[-1] + 0.5)
    assert has_close_elements(numbers, 1.0) is True


# --- Tipos numéricos mistos e casos de ponto flutuante ---

def test_r1_inteiros_sao_aceitos_como_numeros():
    assert has_close_elements([1, 2, 3], 0.5) is False


def test_r1_inteiros_com_par_proximo_retornam_true():
    assert has_close_elements([1, 2, 10], 1.5) is True


def test_r1_mistura_int_e_float_com_par_proximo():
    assert has_close_elements([1, 1.2, 10], 0.5) is True


def test_r1_valores_muito_grandes():
    assert has_close_elements([1e15, 1e15 + 1.0], 2.0) is True


def test_r1_valores_muito_pequenos():
    assert has_close_elements([1e-15, 2e-15], 1e-14) is True


# --- Entradas inválidas (comportamento atual do código) ---

def test_r1_lista_com_none_levanta_type_error():
    # o código itera sobre `numbers` e faz subtração; None não é suportado
    with pytest.raises(TypeError):
        has_close_elements([1.0, None], 0.5)


def test_r1_numbers_none_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements(None, 0.5)


def test_r1_threshold_none_levanta_type_error():
    # a comparação `distance < None` levanta TypeError quando há ao menos dois elementos
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], None)


def test_r1_threshold_none_com_lista_vazia_retorna_false():
    # sem pares, a comparação com threshold nunca é executada
    assert has_close_elements([], None) is False


def test_r1_threshold_none_com_um_elemento_retorna_false():
    assert has_close_elements([1.0], None) is False


def test_r1_string_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements(["a", "b"], 0.5)
