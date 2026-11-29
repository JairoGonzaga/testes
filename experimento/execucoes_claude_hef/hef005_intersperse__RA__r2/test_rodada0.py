import pytest
from alvo import intersperse


# R1 — Inserir 'delimeter' entre cada dois elementos consecutivos de `numbers`


def test_r1_lista_vazia_retorna_lista_vazia():
    assert intersperse([], 4) == []


def test_r1_exemplo_da_docstring():
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_lista_com_um_elemento_nao_recebe_delimitador():
    # Caminho: `if not numbers` falso; laço `numbers[:-1]` vazio; só anexa o último
    assert intersperse([7], 4) == [7]


def test_r1_lista_com_dois_elementos():
    assert intersperse([1, 2], 9) == [1, 9, 2]


def test_r1_delimitador_nao_aparece_nas_extremidades():
    resultado = intersperse([5, 6, 7, 8], 0)
    assert resultado[0] == 5
    assert resultado[-1] == 8
    assert resultado == [5, 0, 6, 0, 7, 0, 8]


def test_r1_quantidade_de_elementos_e_2n_menos_1():
    entrada = list(range(10))
    resultado = intersperse(entrada, -1)
    assert len(resultado) == 2 * len(entrada) - 1


def test_r1_ordem_original_dos_elementos_preservada():
    entrada = [3, 1, 4, 1, 5, 9, 2, 6]
    resultado = intersperse(entrada, 100)
    assert resultado[::2] == entrada


def test_r1_delimitador_em_todas_as_posicoes_internas():
    entrada = [1, 2, 3, 4]
    resultado = intersperse(entrada, 0)
    assert resultado[1::2] == [0, 0, 0]


def test_r1_delimitador_zero():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_delimitador_negativo():
    assert intersperse([1, 2, 3], -5) == [1, -5, 2, -5, 3]


def test_r1_elementos_negativos_na_lista():
    assert intersperse([-1, -2, -3], 4) == [-1, 4, -2, 4, -3]


def test_r1_elementos_repetidos():
    assert intersperse([2, 2, 2], 2) == [2, 2, 2, 2, 2]


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3]
    copia = entrada.copy()
    intersperse(entrada, 4)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = intersperse(entrada, 4)
    assert resultado is not entrada


def test_r1_lista_vazia_com_delimitador_qualquer():
    assert intersperse([], 0) == []
    assert intersperse([], -100) == []


def test_r1_lista_grande():
    entrada = list(range(1000))
    resultado = intersperse(entrada, -7)
    assert len(resultado) == 1999
    assert resultado[0] == 0
    assert resultado[-1] == 999
    assert resultado[1] == -7
