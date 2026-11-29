import pytest
from alvo import find_closest_elements


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_1_par_proximo_com_valor_nao_inteiro():
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_docstring_exemplo_2_elementos_iguais_no_resultado():
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


# ---------------------------------------------------------------------------
# R1 - Ordem de retorno: (menor, maior), independente da ordem de entrada
# ---------------------------------------------------------------------------

def test_r1_retorno_ordenado_quando_menor_vem_depois_na_entrada():
    assert find_closest_elements([2.2, 2.0, 1.0, 5.0]) == (2.0, 2.2)


def test_r1_retorno_ordenado_quando_maior_vem_primeiro_na_entrada():
    assert find_closest_elements([5.0, 2.2, 1.0, 2.0]) == (2.0, 2.2)


def test_r1_retorno_e_tupla():
    resultado = find_closest_elements([1.0, 2.0])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_retorno_menor_primeiro_sempre_menor_ou_igual_ao_segundo():
    a, b = find_closest_elements([10.0, 3.5, 7.25, 3.75, 9.0])
    assert a <= b


# ---------------------------------------------------------------------------
# R1 - Caminho mínimo: lista com exatamente dois elementos
# ---------------------------------------------------------------------------

def test_r1_lista_de_dois_elementos_crescente():
    assert find_closest_elements([1.0, 2.0]) == (1.0, 2.0)


def test_r1_lista_de_dois_elementos_decrescente_retorna_ordenado():
    assert find_closest_elements([2.0, 1.0]) == (1.0, 2.0)


def test_r1_lista_de_dois_elementos_iguais():
    assert find_closest_elements([3.0, 3.0]) == (3.0, 3.0)


# ---------------------------------------------------------------------------
# R1 - Caminho de inicialização (distance is None) e atualização (new_distance < distance)
# ---------------------------------------------------------------------------

def test_r1_primeiro_par_encontrado_e_o_mais_proximo_sem_substituicao():
    # Primeiro par válido já é o de menor distância
    assert find_closest_elements([1.0, 1.1, 10.0, 20.0]) == (1.0, 1.1)


def test_r1_substituicao_quando_par_posterior_tem_distancia_menor():
    # Primeiro par (0, 10) distância 10; depois (4, 5) distância 1
    assert find_closest_elements([0.0, 10.0, 4.0, 5.0]) == (4.0, 5.0)


def test_r1_nao_substitui_quando_distancia_e_igual_ao_melhor_atual():
    # Pares (1,2) e (3,4) têm distância 1; o primeiro encontrado é mantido
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0]) == (1.0, 2.0)


def test_r1_nao_substitui_quando_distancia_e_maior_que_melhor_atual():
    assert find_closest_elements([1.0, 1.5, 100.0]) == (1.0, 1.5)


# ---------------------------------------------------------------------------
# R1 - Comparação estrita (<): valores-limite de distância
# ---------------------------------------------------------------------------

def test_r1_limite_distancia_zero_iguais_vence_diferentes():
    assert find_closest_elements([1.0, 5.0, 7.0, 7.0]) == (7.0, 7.0)


def test_r1_limite_distancia_igual_mantem_primeiro_par_encontrado():
    # (0,5) e (5,10) ambos distância 5; o primeiro percorrido (idx 0,1) é mantido
    assert find_closest_elements([0.0, 5.0, 10.0]) == (0.0, 5.0)


def test_r1_limite_distancia_quase_igual_menor_substitui():
    assert find_closest_elements([0.0, 5.0, 10.0, 5.0001]) == (5.0, 5.0001)


# ---------------------------------------------------------------------------
# R1 - Laço externo/interno: pares com índices distintos, não valores distintos
# ---------------------------------------------------------------------------

def test_r1_valores_repetidos_sao_considerados_pares_validos():
    assert find_closest_elements([4.0, 4.0, 9.0]) == (4.0, 4.0)


def test_r1_multiplos_repetidos_iguais_retorna_par_de_iguais():
    assert find_closest_elements([2.0, 2.0, 2.0]) == (2.0, 2.0)


def test_r1_elemento_nao_compara_consigo_mesmo_com_dois_valores_distintos():
    # Se comparasse consigo mesmo, distância 0 retornaria (1.0, 1.0)
    assert find_closest_elements([1.0, 9.0]) == (1.0, 9.0)


def test_r1_ordem_de_percorrimento_nao_altera_par_vencedor():
    assert find_closest_elements([9.0, 1.0, 5.0, 5.5]) == (5.0, 5.5)


# ---------------------------------------------------------------------------
# R1 - Números negativos, zero e ponto flutuante
# ---------------------------------------------------------------------------

def test_r1_numeros_negativos():
    assert find_closest_elements([-10.0, -3.0, -2.5, 7.0]) == (-3.0, -2.5)


def test_r1_zero_e_valor_proximo():
    assert find_closest_elements([0.0, 0.001, 5.0]) == (0.0, 0.001)


def test_r1_negativo_e_positivo_proximos_atravessando_zero():
    assert find_closest_elements([-0.5, 0.4, 10.0]) == (-0.5, 0.4)


def test_r1_inteiros_em_lista_de_float():
    assert find_closest_elements([1.0, 4.0, 2.0]) == (1.0, 2.0)


# ---------------------------------------------------------------------------
# R1 - Entradas com valores grandes e pequenos
# ---------------------------------------------------------------------------

def test_r1_valores_grandes():
    assert find_closest_elements([1e9, 1e9 + 1.0, 5e9]) == (1e9, 1e9 + 1.0)


def test_r1_valores_muito_pequenos():
    assert find_closest_elements([1e-9, 3e-9, 1e-3]) == (1e-9, 3e-9)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_none():
    # Sem pares possíveis, closest_pair permanece None
    assert find_closest_elements([]) is None


def test_r1_lista_com_um_elemento_retorna_none():
    # Sem pares de índices distintos, closest_pair permanece None
    assert find_closest_elements([3.0]) is None


def test_r1_lista_com_um_elemento_negativo_retorna_none():
    assert find_closest_elements([-1.5]) is None
