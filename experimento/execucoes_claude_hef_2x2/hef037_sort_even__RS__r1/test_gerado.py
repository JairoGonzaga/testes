import pytest

from alvo import sort_even


# R1 — Índices ímpares permanecem idênticos; índices pares ficam ordenados entre si.

def test_r1_docstring_exemplo_1():
    # Exemplo da docstring: lista de tamanho ímpar já ordenada nos pares
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_docstring_exemplo_2():
    # Exemplo da docstring: pares [5, 3] viram [3, 5]; ímpares [6, 4] preservados
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_r1_lista_vazia():
    # Caminho: laço não executa, evens vazio, sem append final
    assert sort_even([]) == []


def test_r1_um_elemento():
    # Caminho: evens com 1 elemento, odds vazio -> entra no if len(evens) > len(odds)
    assert sort_even([7]) == [7]


def test_r1_dois_elementos_ordenados():
    # len(evens) == len(odds) == 1 -> if falso
    assert sort_even([1, 2]) == [1, 2]


def test_r1_dois_elementos_desordenados():
    # Pares: [9] (um só), ímpares: [4]; if falso; ímpares preservados
    assert sort_even([9, 4]) == [9, 4]


def test_r1_tres_elementos_desordenados():
    # evens [3, 1] -> [1, 3]; odds [2]; if len(evens)=2 > 1 -> append evens[-1]
    assert sort_even([3, 2, 1]) == [1, 2, 3]


def test_r1_quatro_elementos_iguais_em_numero():
    # evens [4, 2] -> [2, 4]; odds [1, 3] preservados; if falso
    assert sort_even([4, 1, 2, 3]) == [2, 1, 4, 3]


def test_r1_cinco_elementos_tamanho_impar_com_pares_desordenados():
    # evens [5, 3, 1] -> [1, 3, 5]; odds [0, 9] preservados
    assert sort_even([5, 0, 3, 9, 1]) == [1, 0, 3, 9, 5]


def test_r1_seis_elementos():
    # evens [6, 2, 4] -> [2, 4, 6]; odds [5, 1, 3] preservados
    assert sort_even([6, 5, 2, 1, 4, 3]) == [2, 5, 4, 1, 6, 3]


def test_r1_pares_ja_ordenados_nao_mudam():
    assert sort_even([1, 9, 2, 8, 3, 7]) == [1, 9, 2, 8, 3, 7]


def test_r1_pares_todos_iguais():
    assert sort_even([2, 1, 2, 3, 2]) == [2, 1, 2, 3, 2]


def test_r1_valores_negativos():
    # evens [-1, -5, 0] -> [-5, -1, 0]; odds [10, 20] preservados
    assert sort_even([-1, 10, -5, 20, 0]) == [-5, 10, -1, 20, 0]


def test_r1_valores_repetidos_nos_ímpares_preservados():
    assert sort_even([3, 7, 1, 7, 2, 7]) == [1, 7, 2, 7, 3, 7]


def test_r1_nao_modifica_lista_original_em_ordem_relativa_dos_impares():
    # Ímpares preservados na mesma posição mesmo quando pares são reordenados
    entrada = [10, 1, 5, 2, 0, 3]
    assert sort_even(entrada) == [0, 1, 5, 2, 10, 3]


def test_r1_retorna_nova_lista():
    entrada = [5, 6, 3, 4]
    resultado = sort_even(entrada)
    assert resultado is not entrada
    assert resultado == [3, 6, 5, 4]


def test_r1_entrada_original_nao_e_alterada():
    # evens = l[::2] é cópia; sort não deve mutar l
    entrada = [5, 6, 3, 4]
    sort_even(entrada)
    assert entrada == [5, 6, 3, 4]


def test_r1_strings_ordenadas_lexicograficamente_nos_pares():
    assert sort_even(["c", "x", "a", "y", "b"]) == ["a", "x", "b", "y", "c"]


def test_r1_entrada_invalida_none_levanta_typeerror():
    # Código atual não trata None: l[::2] falha
    with pytest.raises(TypeError):
        sort_even(None)


def test_r1_entrada_invalida_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        sort_even(5)


def test_r1_tuple_retorna_lista():
    # Código atual aceita tuple: fatiamento funciona, retorno é lista
    assert sort_even((5, 6, 3, 4)) == [3, 6, 5, 4]
