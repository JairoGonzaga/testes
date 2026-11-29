import pytest
from alvo import find_closest_elements


# R1 — Seleciona e retorna dois elementos mais próximos entre si, em ordem (menor, maior)

def test_r1_exemplo_docstring_par_mais_proximo_nao_adjacente_na_lista():
    # Exemplo da docstring: 2.0 e 2.2 são os mais próximos e retornados em ordem crescente
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_exemplo_docstring_valores_iguais_sao_aceitos_como_par():
    # Exemplo da docstring: dois valores iguais (2.0 e 2.0) formam o par mais próximo
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_r1_retorna_em_ordem_menor_maior_quando_entrada_esta_desordenada():
    # Os dois elementos devem sair como (menor, maior), independentemente da ordem na entrada
    assert find_closest_elements([2.2, 5.0, 1.0, 2.0, 3.0, 4.0]) == (2.0, 2.2)


def test_r1_retorna_em_ordem_menor_maior_quando_maior_vem_antes_na_entrada():
    assert find_closest_elements([10.0, 7.5, 1.0, 7.4]) == (7.4, 7.5)


def test_r1_par_mais_proximo_pode_estar_em_extremos_da_lista():
    # O par mais próximo não depende de posição: aqui é o primeiro e o último
    assert find_closest_elements([0.0, 100.0, 50.0, 0.5]) == (0.0, 0.5)


def test_r1_lista_com_exatamente_dois_elementos_retorna_esses_dois_em_ordem():
    # Limite inferior declarado: comprimento mínimo de dois
    assert find_closest_elements([5.0, 1.0]) == (1.0, 5.0)


def test_r1_lista_com_exatamente_dois_elementos_iguais():
    assert find_closest_elements([3.0, 3.0]) == (3.0, 3.0)


def test_r1_valores_negativos_sao_tratados_normalmente():
    assert find_closest_elements([-5.0, -1.0, -4.9, 10.0]) == (-5.0, -4.9)


def test_r1_valores_decimais_proximos_sao_identificados():
    assert find_closest_elements([1.001, 1.5, 1.0015, 9.0]) == (1.001, 1.0015)


def test_r1_resultado_e_tupla_de_dois_elementos():
    resultado = find_closest_elements([1.0, 4.0, 4.5])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert resultado == (4.0, 4.5)


def test_r1_resultado_contem_elementos_da_lista_de_entrada():
    numeros = [7.0, 2.5, 9.1, 2.6, 8.0]
    menor, maior = find_closest_elements(numeros)
    assert menor in numeros
    assert maior in numeros


def test_r1_resultado_satisfaz_menor_antes_de_maior():
    menor, maior = find_closest_elements([3.3, 1.1, 3.2, 8.0])
    assert menor <= maior
