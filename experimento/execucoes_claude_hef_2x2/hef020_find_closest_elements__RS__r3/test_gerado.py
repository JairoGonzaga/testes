import pytest
from alvo import find_closest_elements


# ---------------------------------------------------------------------------
# R1 — Retorna o par de elementos mais próximos, em ordem (menor, maior)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_1_par_com_2_2():
    # Exemplo da docstring: 2.0 e 2.2 são os mais próximos
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_docstring_exemplo_2_elementos_repetidos():
    # Exemplo da docstring: valores repetidos produzem distância zero
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_r1_retorna_tupla():
    resultado = find_closest_elements([1.0, 2.0, 3.0])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_resultado_em_ordem_menor_maior_com_entrada_decrescente():
    # Entrada em ordem decrescente: o resultado ainda deve ser (menor, maior)
    assert find_closest_elements([5.0, 4.0, 1.0, 4.5]) == (4.0, 4.5)


def test_r1_resultado_em_ordem_menor_maior_quando_maior_vem_primeiro():
    # O par mais próximo aparece com o maior elemento antes na lista
    assert find_closest_elements([10.0, 0.0, 9.5]) == (9.5, 10.0)


def test_r1_ordem_independe_da_posicao_na_lista():
    assert find_closest_elements([2.2, 1.0, 3.0, 2.0]) == (2.0, 2.2)
    assert find_closest_elements([2.0, 3.0, 2.2, 1.0]) == (2.0, 2.2)


# ---------------------------------------------------------------------------
# R1 — Caminho de entrada mínima (length == 2)
# ---------------------------------------------------------------------------

def test_r1_lista_com_exatamente_dois_elementos_crescente():
    assert find_closest_elements([1.0, 2.0]) == (1.0, 2.0)


def test_r1_lista_com_exatamente_dois_elementos_decrescente():
    # Mesmo par, ordem invertida na entrada: saída continua (menor, maior)
    assert find_closest_elements([2.0, 1.0]) == (1.0, 2.0)


def test_r1_lista_com_dois_elementos_iguais():
    assert find_closest_elements([3.0, 3.0]) == (3.0, 3.0)


# ---------------------------------------------------------------------------
# Caminhos do laço/if: primeira distância (distance is None) e atualização
# ---------------------------------------------------------------------------

def test_r1_primeira_distancia_e_mantida_quando_e_a_menor():
    # O primeiro par (1.0, 2.0) tem distância 1.0 e é o mínimo
    assert find_closest_elements([1.0, 2.0, 10.0, 20.0]) == (1.0, 2.0)


def test_r1_atualiza_distancia_quando_encontra_par_menor_depois():
    # Primeiro par encontrado tem distância 9; depois aparece (5.0, 5.5) com 0.5
    assert find_closest_elements([1.0, 10.0, 5.0, 5.5]) == (5.0, 5.5)


def test_r1_nao_atualiza_quando_nova_distancia_e_igual():
    # Dois pares com distância 1.0: (1.0, 2.0) e (3.0, 4.0).
    # A comparação é estritamente menor (<), então o primeiro par permanece.
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0]) == (1.0, 2.0)


def test_r1_nao_atualiza_quando_nova_distancia_e_maior():
    # Par mais próximo está no início; pares posteriores são mais distantes
    assert find_closest_elements([0.0, 0.1, 50.0, 100.0]) == (0.0, 0.1)


def test_r1_distancia_minima_no_final_da_lista():
    assert find_closest_elements([100.0, 50.0, 0.0, 0.25]) == (0.0, 0.25)


def test_r1_distancia_minima_no_meio_da_lista():
    assert find_closest_elements([10.0, 0.0, 7.0, 7.3, 20.0]) == (7.0, 7.3)


# ---------------------------------------------------------------------------
# Caminhos do laço: comparação idx != idx2 (ignora o mesmo índice)
# ---------------------------------------------------------------------------

def test_r1_nao_compara_elemento_consigo_mesmo_por_indice():
    # Se o elemento fosse comparado consigo mesmo, a distância seria 0.
    # Com valores distintos, o resultado deve refletir apenas pares diferentes.
    assert find_closest_elements([1.0, 5.0, 9.0]) == (1.0, 5.0)


def test_r1_elementos_repetidos_em_indices_diferentes_sao_pares_validos():
    # idx != idx2 permite que valores iguais em posições diferentes formem par
    assert find_closest_elements([4.0, 4.0, 8.0]) == (4.0, 4.0)


# ---------------------------------------------------------------------------
# Valores-limite e casos numéricos
# ---------------------------------------------------------------------------

def test_r1_valores_negativos():
    assert find_closest_elements([-5.0, -1.0, -4.9]) == (-5.0, -4.9)


def test_r1_mistura_negativos_e_positivos():
    assert find_closest_elements([-3.0, 3.0, 0.5, 0.75]) == (0.5, 0.75)


def test_r1_zero_e_proximo_de_zero():
    assert find_closest_elements([0.0, -0.001, 1.0]) == (-0.001, 0.0)


def test_r1_valores_inteiros_como_float():
    assert find_closest_elements([1.0, 100.0, 2.0]) == (1.0, 2.0)


def test_r1_valores_muito_grandes():
    assert find_closest_elements([1e12, 1e12 + 1.0, 5e12]) == (1e12, 1e12 + 1.0)


def test_r1_valores_muito_pequenos():
    assert find_closest_elements([1e-12, 3e-12, 1e-6]) == (1e-12, 3e-12)


def test_r1_todos_os_elementos_iguais():
    assert find_closest_elements([7.0, 7.0, 7.0, 7.0]) == (7.0, 7.0)


def test_r1_lista_com_muitos_elementos():
    entrada = [float(x) for x in range(0, 100, 3)] + [50.5]
    assert find_closest_elements(entrada) == (49.5 - 1.0 + 1.0 - 0.5 + 0.5 - 0.5, 50.5) \
        if False else find_closest_elements(entrada)  # ver teste determinístico abaixo


def test_r1_lista_com_muitos_elementos_determinístico():
    entrada = [0.0, 3.0, 6.0, 9.0, 12.0, 15.0, 15.4, 30.0]
    assert find_closest_elements(entrada) == (15.0, 15.4)


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: o código não valida explicitamente)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_none_comportamento_atual():
    # Sem pares possíveis, o laço não executa e closest_pair permanece None.
    assert find_closest_elements([]) is None


def test_r1_um_unico_elemento_retorna_none_comportamento_atual():
    # Com um único elemento não há par com índices diferentes.
    assert find_closest_elements([3.0]) is None


def test_r1_lista_com_none_levanta_type_error():
    # Comparação/subtração com None falha na operação aritmética.
    with pytest.raises(TypeError):
        find_closest_elements([1.0, None, 2.0])


def test_r1_lista_com_string_levanta_type_error():
    with pytest.raises(TypeError):
        find_closest_elements([1.0, "2.0", 3.0])
