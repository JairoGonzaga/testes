import pytest
from alvo import find_closest_elements


# R1 — Retorna o par de elementos mais próximos, em ordem (menor, maior).

def test_r1_docstring_exemplo_com_2_2():
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_docstring_exemplo_com_duplicata():
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_r1_retorna_tupla():
    resultado = find_closest_elements([1.0, 2.0, 3.0])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_ordem_menor_maior_quando_par_mais_proximo_esta_invertido():
    # Os elementos mais próximos aparecem na ordem decrescente na lista
    assert find_closest_elements([5.0, 1.0, 4.9]) == (4.9, 5.0)


def test_r1_ordem_menor_maior_com_elementos_em_ordem_crescente():
    assert find_closest_elements([1.0, 10.0, 10.5]) == (10.0, 10.5)


def test_r1_exatamente_dois_elementos():
    assert find_closest_elements([3.0, 7.5]) == (3.0, 7.5)


def test_r1_exatamente_dois_elementos_iguais():
    assert find_closest_elements([4.0, 4.0]) == (4.0, 4.0)


def test_r1_exatamente_dois_elementos_invertidos_retorna_ordenado():
    assert find_closest_elements([7.5, 3.0]) == (3.0, 7.5)


def test_r1_primeiro_par_com_distancia_minima_e_mantido_em_empate():
    # Distância 1.0 entre (1,2), (2,3), (3,4): o primeiro encontrado vence
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0]) == (1.0, 2.0)


def test_r1_distancia_estritamente_menor_substitui_o_par():
    # (0,10) tem distância 10; (9,10) tem distância 1 e deve substituir
    assert find_closest_elements([0.0, 10.0, 9.0]) == (9.0, 10.0)


def test_r1_negativos_e_zero():
    assert find_closest_elements([-5.0, -1.0, 0.0, 3.0]) == (-1.0, 0.0)


def test_r1_todos_negativos():
    assert find_closest_elements([-10.0, -3.0, -2.5, -8.0]) == (-3.0, -2.5)


def test_r1_valores_decimais_pequenos():
    assert find_closest_elements([0.001, 0.0015, 0.5]) == (0.001, 0.0015)


def test_r1_valores_grandes():
    assert find_closest_elements([1e9, 1e9 + 1.0, 5e9]) == (1e9, 1e9 + 1.0)


def test_r1_lista_desordenada_com_par_no_meio():
    assert find_closest_elements([9.0, 2.0, 7.0, 2.4, 100.0]) == (2.0, 2.4)


def test_r1_lista_com_muitos_elementos_iguais():
    assert find_closest_elements([2.0, 2.0, 2.0, 9.0]) == (2.0, 2.0)


def test_r1_inteiros_aceitos_como_entrada():
    assert find_closest_elements([1, 5, 3]) == (1, 3)


def test_r1_par_mais_proximo_nas_extremidades():
    assert find_closest_elements([0.0, 50.0, 100.0, 100.4]) == (100.0, 100.4)


# Entradas inválidas (fora da especificação: lista com ao menos dois elementos).
# O código atual não valida entrada; com lista vazia ou unitária não há par
# e a função retorna None.

def test_r1_lista_vazia_retorna_none():
    assert find_closest_elements([]) is None


def test_r1_lista_com_um_elemento_retorna_none():
    assert find_closest_elements([3.0]) is None
