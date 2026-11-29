import pytest
from alvo import find_closest_elements


# R1 — Seleciona e retorna dois elementos mais próximos entre si,
# em ordem (menor, maior), a partir de uma lista de comprimento >= 2.

def test_r1_exemplo_docstring_pares_distintos():
    # Exemplo da docstring: 2.0 e 2.2 são os mais próximos.
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_exemplo_docstring_valores_repetidos():
    # Exemplo da docstring: dois elementos iguais (2.0) são os mais próximos.
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_r1_retorna_em_ordem_menor_maior_mesmo_com_entrada_invertida():
    # A ordem de retorno não depende da ordem da entrada.
    assert find_closest_elements([2.2, 5.0, 4.0, 3.0, 2.0, 1.0]) == (2.0, 2.2)


def test_r1_par_mais_proximo_nao_e_vizinho_na_lista():
    # Os mais próximos estão em posições distantes da lista.
    assert find_closest_elements([10.0, 1.0, 50.0, 7.5, 100.0, 7.4]) == (7.4, 7.5)


def test_r1_comprimento_minimo_dois_elementos():
    # Fronteira: lista com exatamente dois elementos.
    assert find_closest_elements([3.0, 1.0]) == (1.0, 3.0)


def test_r1_comprimento_minimo_dois_elementos_iguais():
    # Fronteira: dois elementos iguais.
    assert find_closest_elements([4.5, 4.5]) == (4.5, 4.5)


def test_r1_numeros_negativos():
    assert find_closest_elements([-10.0, -3.0, -2.9, 5.0]) == (-3.0, -2.9)


def test_r1_numeros_negativos_e_positivos_cruzando_zero():
    # Par mais próximo cruza o zero.
    assert find_closest_elements([-0.1, 4.0, 0.2, 9.0]) == (-0.1, 0.2)


def test_r1_valores_decimais_pequenos():
    assert find_closest_elements([0.001, 0.5, 0.0015, 1.0]) == (0.001, 0.0015)


def test_r1_retorno_e_tupla_de_dois_elementos():
    resultado = find_closest_elements([1.0, 2.0, 3.0])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_resultado_pertence_a_lista_de_entrada():
    numeros = [1.0, 8.0, 3.5, 3.9, 20.0]
    menor, maior = find_closest_elements(numeros)
    assert menor in numeros
    assert maior in numeros


def test_r1_menor_sempre_menor_ou_igual_ao_maior():
    menor, maior = find_closest_elements([9.0, 2.0, 2.5, 7.0])
    assert menor <= maior


def test_r1_par_com_diferenca_minima_entre_todos_os_pares():
    numeros = [1.0, 4.0, 9.0, 4.2, 15.0]
    menor, maior = find_closest_elements(numeros)
    diferenca_escolhida = maior - menor
    for i in range(len(numeros)):
        for j in range(i + 1, len(numeros)):
            assert abs(numeros[i] - numeros[j]) >= diferenca_escolhida
