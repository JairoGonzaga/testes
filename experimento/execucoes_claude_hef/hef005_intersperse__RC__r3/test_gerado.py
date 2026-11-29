import pytest
from alvo import intersperse


# R1 — Insere 'delimeter' entre cada dois elementos consecutivos de `numbers`.

# Caminho: if not numbers -> True (lista vazia)
def test_r1_lista_vazia_retorna_lista_vazia():
    assert intersperse([], 4) == []


def test_r1_lista_vazia_com_delimitador_zero():
    assert intersperse([], 0) == []


def test_r1_lista_vazia_com_delimitador_negativo():
    assert intersperse([], -7) == []


# Caminho: if not numbers -> False (lista com exatamente um elemento)
def test_r1_um_elemento_nao_recebe_delimitador():
    assert intersperse([1], 4) == [1]


def test_r1_um_elemento_zero():
    assert intersperse([0], 4) == [0]


def test_r1_um_elemento_negativo():
    assert intersperse([-5], 9) == [-5]


# Caminho: laço for numbers[:-1] com 0 iterações (apenas o último elemento)
# e laço com 1 iteração (dois elementos), e com várias iterações.
def test_r1_dois_elementos_insere_uma_vez():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_r1_exemplo_da_docstring():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_quatro_elementos_insere_tres_vezes():
    assert intersperse([10, 20, 30, 40], 0) == [10, 0, 20, 0, 30, 0, 40]


def test_r1_muitos_elementos_numero_de_delimitadores():
    numeros = list(range(1, 11))  # 10 elementos
    resultado = intersperse(numeros, 99)
    assert resultado == [1, 99, 2, 99, 3, 99, 4, 99, 5, 99,
                         6, 99, 7, 99, 8, 99, 9, 99, 10]
    assert len(resultado) == 2 * len(numeros) - 1
    assert resultado.count(99) == len(numeros) - 1


# Valores-limite do delimitador
def test_r1_delimitador_zero():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_delimitador_negativo():
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_r1_delimitador_igual_a_elemento():
    assert intersperse([4, 4, 4], 4) == [4, 4, 4, 4, 4]


# Valores-limite dos elementos
def test_r1_elementos_negativos():
    assert intersperse([-1, -2, -3], 5) == [-1, 5, -2, 5, -3]


def test_r1_elementos_zero():
    assert intersperse([0, 0], 7) == [0, 7, 0]


def test_r1_elementos_mistos_com_delimitador_negativo():
    assert intersperse([3, 0, -3], -9) == [3, -9, 0, -9, -3]


# Não-mutação da entrada (comportamento atual: retorna nova lista)
def test_r1_nao_altera_lista_original():
    original = [1, 2, 3]
    intersperse(original, 4)
    assert original == [1, 2, 3]


def test_r1_retorna_nova_instancia_de_lista():
    original = [1, 2, 3]
    resultado = intersperse(original, 4)
    assert resultado is not original
    assert isinstance(resultado, list)


# Entradas inválidas: o código não as trata explicitamente; fixa-se o
# comportamento atual decorrente de tipos não numéricos.
def test_r1_lista_de_strings_mantem_tipos_e_delimitador_como_str():
    assert intersperse(["a", "b"], "-") == ["a", "-", "b"]


def test_r1_delimitador_none_e_inserido_como_none():
    assert intersperse([1, 2], None) == [1, None, 2]


