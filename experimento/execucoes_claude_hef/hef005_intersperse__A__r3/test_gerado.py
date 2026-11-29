import pytest
from alvo import intersperse


# R1 — Inserir 'delimeter' entre cada dois elementos consecutivos da lista `numbers`.

def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo da docstring: intersperse([], 4) -> []
    assert intersperse([], 4) == []


def test_r1_exemplo_da_docstring_tres_elementos():
    # Exemplo da docstring: intersperse([1, 2, 3], 4) -> [1, 4, 2, 4, 3]
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_um_elemento_nao_recebe_delimitador():
    # Não há dois elementos consecutivos, logo nenhum delimitador é inserido.
    assert intersperse([7], 4) == [7]


def test_r1_dois_elementos_recebem_um_delimitador_entre_eles():
    assert intersperse([1, 2], 9) == [1, 9, 2]


def test_r1_delimitador_negativo_e_inserido_corretamente():
    assert intersperse([1, 2, 3], -5) == [1, -5, 2, -5, 3]


def test_r1_delimitador_zero_e_inserido_corretamente():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_elementos_negativos_sao_preservados():
    assert intersperse([-1, -2, -3], 4) == [-1, 4, -2, 4, -3]


def test_r1_elementos_repetidos_sao_preservados_na_ordem():
    assert intersperse([2, 2, 2], 0) == [2, 0, 2, 0, 2]


def test_r1_tamanho_do_resultado_e_2n_menos_1_para_n_maior_que_zero():
    numbers = [10, 20, 30, 40, 50]
    result = intersperse(numbers, 0)
    assert len(result) == 2 * len(numbers) - 1


def test_r1_elementos_originais_mantem_ordem_nas_posicoes_pares():
    numbers = [5, 6, 7, 8]
    result = intersperse(numbers, 99)
    assert result[0::2] == numbers


def test_r1_delimitador_ocupa_posicoes_impares():
    numbers = [5, 6, 7, 8]
    result = intersperse(numbers, 99)
    assert result[1::2] == [99] * (len(numbers) - 1)


def test_r1_nao_modifica_lista_de_entrada():
    numbers = [1, 2, 3]
    intersperse(numbers, 4)
    assert numbers == [1, 2, 3]
