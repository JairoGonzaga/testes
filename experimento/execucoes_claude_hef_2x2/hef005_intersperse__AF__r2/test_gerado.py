import pytest
from alvo import intersperse


# R1 — Insere 'delimeter' entre cada dois elementos consecutivos da lista `numbers`


def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo da docstring: intersperse([], 4) -> []
    assert intersperse([], 4) == []


def test_r1_exemplo_da_docstring_insere_delimitador_entre_elementos():
    # Exemplo da docstring: intersperse([1, 2, 3], 4) -> [1, 4, 2, 4, 3]
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_lista_com_um_elemento_nao_recebe_delimitador():
    # Não há dois elementos consecutivos, portanto nenhum delimitador é inserido
    assert intersperse([7], 4) == [7]


def test_r1_lista_com_dois_elementos_recebe_um_delimitador():
    # Apenas um par consecutivo, logo um único delimitador entre eles
    assert intersperse([1, 2], 9) == [1, 9, 2]


def test_r1_delimitador_nao_aparece_nas_extremidades():
    # O delimitador deve aparecer somente entre elementos, nunca no início ou no fim
    resultado = intersperse([5, 6, 7, 8], 0)
    assert resultado[0] != 0 or resultado[0] == 5
    assert resultado[0] == 5
    assert resultado[-1] == 8


def test_r1_numero_de_delimitadores_e_uma_unidade_menor_que_elementos():
    # Para n elementos existem n-1 pares consecutivos, logo n-1 delimitadores
    numbers = [1, 2, 3, 4, 5]
    resultado = intersperse(numbers, 0)
    assert len(resultado) == 2 * len(numbers) - 1
    assert resultado.count(0) == len(numbers) - 1


def test_r1_elementos_originais_mantem_ordem_relativa():
    # Removendo os delimitadores, a sequência original deve ser preservada na mesma ordem
    numbers = [10, 20, 30, 40]
    resultado = intersperse(numbers, -1)
    assert resultado[::2] == numbers


def test_r1_delimitador_nulo_zero_e_inserido_corretamente():
    # O delimitador é um inteiro qualquer, incluindo zero
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_delimitador_negativo_e_inserido_corretamente():
    # O delimitador é um inteiro qualquer, incluindo negativos
    assert intersperse([1, 2, 3], -5) == [1, -5, 2, -5, 3]


def test_r1_elementos_repetidos_sao_preservados():
    # Valores repetidos na entrada devem continuar aparecendo na saída
    assert intersperse([2, 2, 2], 8) == [2, 8, 2, 8, 2]


def test_r1_nao_modifica_lista_de_entrada():
    # A lista original não deve ser alterada pela operação
    numbers = [1, 2, 3]
    intersperse(numbers, 4)
    assert numbers == [1, 2, 3]
