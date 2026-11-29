import pytest
from alvo import compare


# R1 - Exemplos da docstring
def test_r1_exemplo_1_docstring():
    # Regra R1: exemplo literal da docstring
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_r1_exemplo_2_docstring():
    # Regra R1: segundo exemplo literal da docstring
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


# R1 - Acerto total resulta em zeros
def test_r1_todos_acertos_retorna_zeros():
    # Regra R1: palpite correto em cada índice gera 0
    assert compare([7, 3, 9], [7, 3, 9]) == [0, 0, 0]


# R1 - Erro é a diferença absoluta (não a diferença sinalizada)
def test_r1_diferenca_absoluta_palpite_maior_que_placar():
    # Regra R1: palpite maior que o placar -> |guess - score|
    assert compare([2], [10]) == [8]


def test_r1_diferenca_absoluta_palpite_menor_que_placar():
    # Regra R1: palpite menor que o placar -> |guess - score|
    assert compare([10], [2]) == [8]


# R1 - Valores zero e negativos são tratados pela mesma fórmula
def test_r1_placar_zero_com_palpite_zero_resulta_zero():
    # Regra R1: acerto com zero é acerto
    assert compare([0], [0]) == [0]


def test_r1_palpite_negativo_gera_diferenca_absoluta():
    # Regra R1: palpite negativo, erro é |guess - score|
    assert compare([0], [-5]) == [5]


def test_r1_placar_e_palpite_negativos_iguais_resulta_zero():
    # Regra R1: acerto com valores negativos
    assert compare([-3], [-3]) == [0]


def test_r1_placares_negativos_diferentes_valor_absoluto():
    # Regra R1: |(-2) - (-7)| = 5
    assert compare([-2], [-7]) == [5]


# R1 - Fronteira: listas vazias
def test_r1_listas_vazias_retornam_lista_vazia():
    # Regra R1: arrays de mesmo tamanho (zero) geram array de mesmo tamanho (zero)
    assert compare([], []) == []


# R1 - Fronteira: um único elemento
def test_r1_um_elemento_acerto():
    # Regra R1: tamanho 1, acerto
    assert compare([5], [5]) == [0]


def test_r1_um_elemento_erro():
    # Regra R1: tamanho 1, erro
    assert compare([5], [6]) == [1]


# R1 - Mesmo tamanho e mesma ordem por índice
def test_r1_resultado_mantem_tamanho_da_entrada():
    # Regra R1: o retorno tem o mesmo comprimento dos arrays de entrada
    game = [1, 2, 3, 4]
    guess = [4, 3, 2, 1]
    result = compare(game, guess)
    assert len(result) == len(game)


def test_r1_resultado_respeita_ordem_dos_indices():
    # Regra R1: cada índice é comparado com o mesmo índice
    assert compare([1, 2, 3], [3, 2, 1]) == [2, 0, 2]


# R1 - Valores grandes
def test_r1_valores_grandes_diferenca_absoluta():
    # Regra R1: diferença absoluta com grandes magnitudes
    assert compare([1000000], [-1000000]) == [2000000]
