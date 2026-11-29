import pytest
from alvo import intersperse


# R1 — Inserir 'delimeter' entre cada dois elementos consecutivos da lista `numbers`.

def test_r1_lista_vazia_retorna_lista_vazia():
    # R1: exemplo da docstring — lista vazia não tem pares consecutivos.
    assert intersperse([], 4) == []


def test_r1_exemplo_da_docstring_tres_elementos():
    # R1: exemplo da docstring.
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_um_elemento_nao_recebe_delimitador():
    # R1: não há dois elementos consecutivos, portanto nenhum delimitador é inserido.
    assert intersperse([7], 4) == [7]


def test_r1_dois_elementos_recebem_um_delimitador():
    # R1: exatamente um par consecutivo, logo exatamente uma inserção.
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_r1_quantidade_de_delimitadores_e_n_menos_um():
    # R1: para n elementos existem n-1 pares consecutivos.
    numbers = [10, 20, 30, 40, 50]
    result = intersperse(numbers, 0)
    assert len(result) == len(numbers) + (len(numbers) - 1)
    assert result[1::2] == [0] * (len(numbers) - 1)


def test_r1_elementos_originais_mantem_ordem_nas_posicoes_pares():
    # R1: os elementos originais permanecem na mesma ordem, separados pelo delimitador.
    numbers = [5, 6, 7, 8]
    assert intersperse(numbers, 9) == [5, 9, 6, 9, 7, 9, 8]


def test_r1_delimitador_negativo():
    # R1: o delimitador é um inteiro qualquer, inclusive negativo.
    assert intersperse([1, 2, 3], -1) == [1, -1, 2, -1, 3]


def test_r1_delimitador_zero():
    # R1: zero é um inteiro válido como delimitador.
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_elementos_negativos_na_lista():
    # R1: valores negativos em `numbers` são tratados como quaisquer outros inteiros.
    assert intersperse([-1, -2, -3], 4) == [-1, 4, -2, 4, -3]


def test_r1_delimitador_igual_a_elemento_da_lista():
    # R1: o delimitador é inserido independentemente do valor dos elementos.
    assert intersperse([4, 4, 4], 4) == [4, 4, 4, 4, 4]


def test_r1_nao_modifica_lista_de_entrada():
    # R1: a função produz uma nova lista; a entrada não deve ser alterada.
    numbers = [1, 2, 3]
    intersperse(numbers, 4)
    assert numbers == [1, 2, 3]
