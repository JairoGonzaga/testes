import pytest
from alvo import find_closest_elements


# R1 — Seleciona e retorna dois números da lista mais próximos entre si,
# em ordem (menor, maior).

def test_r1_exemplo_docstring_par_mais_proximo_nao_adjacente_na_lista():
    # Exemplo da docstring: 2.0 e 2.2 são os mais próximos.
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_exemplo_docstring_valores_duplicados():
    # Exemplo da docstring: dois valores iguais (2.0) são os mais próximos (distância zero).
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_r1_retorna_em_ordem_menor_maior_quando_entrada_desordenada():
    # O par mais próximo deve ser retornado como (menor, maior),
    # mesmo que na entrada o maior venha antes.
    assert find_closest_elements([2.2, 5.0, 4.0, 1.0, 2.0, 3.0]) == (2.0, 2.2)


def test_r1_retorna_em_ordem_menor_maior_com_par_no_fim_da_lista():
    resultado = find_closest_elements([10.0, 50.0, 3.5, 3.4])
    assert resultado == (3.4, 3.5)
    assert resultado[0] <= resultado[1]


def test_r1_retorno_e_tupla_de_dois_elementos():
    resultado = find_closest_elements([1.0, 2.0])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_lista_com_exatamente_dois_elementos():
    # Limite inferior: lista de comprimento 2 é válida e deve retornar os dois elementos.
    assert find_closest_elements([1.0, 2.0]) == (1.0, 2.0)


def test_r1_lista_com_dois_elementos_iguais():
    assert find_closest_elements([7.5, 7.5]) == (7.5, 7.5)


def test_r1_lista_com_dois_elementos_em_ordem_decrescente():
    # Mesmo com dois elementos fora de ordem, a saída deve ser (menor, maior).
    assert find_closest_elements([9.0, 4.0]) == (4.0, 9.0)


def test_r1_numeros_negativos():
    assert find_closest_elements([-5.0, -1.0, -4.9, 10.0]) == (-5.0, -4.9)


def test_r1_numeros_negativos_e_positivos_cruzando_zero():
    assert find_closest_elements([-0.3, 0.1, 5.0, 0.2]) == (0.1, 0.2)


def test_r1_par_mais_proximo_e_o_de_menor_distancia_global():
    # Entre vários pares, deve escolher o de menor diferença absoluta.
    # Diferenças: (1,2)=1.0, (10,10.5)=0.5, (20,20.05)=0.05 -> vence (20, 20.05).
    assert find_closest_elements([1.0, 2.0, 10.0, 10.5, 20.0, 20.05]) == (20.0, 20.05)


def test_r1_valores_flutuantes_pequenos():
    assert find_closest_elements([0.001, 0.0021, 0.5, 0.0029]) == (0.0021, 0.0029)
