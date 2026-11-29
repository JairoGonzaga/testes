import pytest
from alvo import find_closest_elements


# ---------------------------------------------------------------------------
# R1 — Retorna o par de números mais próximos entre si, em ordem crescente
#      (menor, maior), conforme a docstring.
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_com_2_2():
    # Exemplo 1 da docstring
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_docstring_exemplo_com_2_0_repetido():
    # Exemplo 2 da docstring: valores repetidos produzem distância zero
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_r1_retorna_tupla():
    resultado = find_closest_elements([1.0, 2.0, 3.0])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_resultado_em_ordem_menor_maior_com_entrada_decrescente():
    # A ordenação deve ser (menor, maior) independentemente da ordem da entrada
    assert find_closest_elements([5.0, 4.0, 1.0, 4.5]) == (4.0, 4.5)


def test_r1_resultado_em_ordem_menor_maior_quando_menor_vem_depois():
    assert find_closest_elements([10.0, 3.0, 3.4, 20.0]) == (3.0, 3.4)


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: inicialização (distance is None) e atualização
#      (new_distance < distance) do laço.
# ---------------------------------------------------------------------------

def test_r1_caminho_inicializacao_dois_elementos():
    # Com apenas dois elementos só ocorre a inicialização de distance/closest_pair
    assert find_closest_elements([1.0, 3.0]) == (1.0, 3.0)


def test_r1_caminho_inicializacao_dois_elementos_ordem_invertida():
    assert find_closest_elements([3.0, 1.0]) == (1.0, 3.0)


def test_r1_caminho_atualizacao_quando_novo_par_e_mais_proximo():
    # O primeiro par encontrado é (1.0, 9.0) com distância 8;
    # depois aparece um par mais próximo (4.0, 4.5), que deve substituí-lo
    assert find_closest_elements([1.0, 9.0, 4.0, 4.5]) == (4.0, 4.5)


def test_r1_caminho_sem_atualizacao_quando_par_inicial_ja_e_o_melhor():
    # O par (1.0, 1.1) é encontrado logo no início e nenhum outro é menor
    assert find_closest_elements([1.0, 1.1, 50.0, 100.0]) == (1.0, 1.1)


def test_r1_caminho_sem_atualizacao_quando_distancia_e_igual():
    # new_distance < distance é estrito: empates mantêm o primeiro par encontrado.
    # Pares com distância 1.0: (1.0, 2.0), (3.0, 4.0), (5.0, 6.0)
    # A ordem de varredura (i, j) encontra primeiro (1.0, 2.0) como (idx=0, idx2=1)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 6.0]) == (1.0, 2.0)


def test_r1_empate_mantem_primeiro_par_encontrado_mesmo_com_ordem_diferente():
    # Dois pares com distância 0.5: (10.0, 10.5) aparece primeiro na lista
    assert find_closest_elements([10.0, 10.5, 20.0, 20.5]) == (10.0, 10.5)


def test_r1_atualizacao_sucessiva_ate_o_menor_par():
    # Várias atualizações: distâncias encontradas caem até chegar a (7.0, 7.01)
    assert find_closest_elements([0.0, 100.0, 50.0, 25.0, 7.0, 7.01]) == (7.0, 7.01)


# ---------------------------------------------------------------------------
# R1 — Comparações de limite: a condição `idx != idx2` (exclui o mesmo
#      elemento) e a comparação de distância `<`.
# ---------------------------------------------------------------------------

def test_r1_nao_compara_elemento_consigo_mesmo_por_indice():
    # Se o mesmo índice fosse comparado, a distância seria 0 e o par seria (x, x).
    # Com valores distintos, o resultado precisa ser um par de elementos diferentes.
    assert find_closest_elements([1.0, 5.0, 9.0]) == (1.0, 5.0)


def test_r1_valores_iguais_em_indices_diferentes_sao_comparados():
    # Elementos iguais em índices diferentes devem ser considerados (distância 0)
    assert find_closest_elements([7.0, 7.0, 100.0]) == (7.0, 7.0)


def test_r1_distancia_zero_vence_qualquer_outro_par():
    assert find_closest_elements([3.0, 8.0, 3.0, 1.0]) == (3.0, 3.0)


# ---------------------------------------------------------------------------
# R1 — Valores numéricos especiais e de fronteira.
# ---------------------------------------------------------------------------

def test_r1_numeros_negativos():
    assert find_closest_elements([-10.0, -3.0, -2.5, 4.0]) == (-3.0, -2.5)


def test_r1_mistura_negativos_e_positivos_cruzando_zero():
    assert find_closest_elements([-0.2, 5.0, 0.1, 9.0]) == (-0.2, 0.1)


def test_r1_valores_fracionarios_muito_proximos():
    assert find_closest_elements([1.000001, 1.000002, 2.0]) == (1.000001, 1.000002)


def test_r1_inteiros_como_float():
    assert find_closest_elements([10.0, 20.0, 31.0, 30.0]) == (30.0, 31.0)


def test_r1_zero_e_valor_muito_pequeno():
    assert find_closest_elements([0.0, 1e-9, 5.0]) == (0.0, 1e-9)


def test_r1_valores_grandes():
    assert find_closest_elements([1e12, 1e12 + 1.0, 5e12]) == (1e12, 1e12 + 1.0)


def test_r1_lista_com_muitos_elementos_repetidos():
    assert find_closest_elements([4.0, 4.0, 4.0, 4.0]) == (4.0, 4.0)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / limites da especificação.
#      A especificação exige lista de comprimento >= 2. O código atual não
#      valida isso explicitamente; com lista de tamanho < 2 o laço nunca
#      inicializa closest_pair e a função devolve None.
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_none():
    # Comportamento atual para entrada fora da especificação (len < 2)
    assert find_closest_elements([]) is None


def test_r1_lista_com_um_elemento_retorna_none():
    # Comportamento atual para entrada fora da especificação (len < 2)
    assert find_closest_elements([3.0]) is None


def test_r1_lista_com_dois_elementos_no_limite_minimo_valido():
    # Menor entrada válida segundo a especificação
    assert find_closest_elements([2.0, 2.0]) == (2.0, 2.0)
