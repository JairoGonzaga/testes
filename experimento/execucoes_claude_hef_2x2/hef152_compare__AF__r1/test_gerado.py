import pytest
from alvo import compare


# R1 — Para cada índice, retorna 0 se o palpite acertou o placar,
#      caso contrário retorna o valor absoluto da diferença |placar - palpite|.


def test_r1_exemplo_1_da_docstring():
    # Exemplo fornecido na especificação
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_r1_exemplo_2_da_docstring():
    # Exemplo fornecido na especificação
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_r1_todos_acertos_retorna_zeros():
    assert compare([3, 1, 4, 1, 5], [3, 1, 4, 1, 5]) == [0, 0, 0, 0, 0]


def test_r1_todos_erros():
    assert compare([1, 2, 3], [4, 5, 6]) == [3, 3, 3]


def test_r1_diferenca_absoluta_palpite_maior_que_placar():
    assert compare([2], [10]) == [8]


def test_r1_diferenca_absoluta_palpite_menor_que_placar():
    assert compare([10], [2]) == [8]


def test_r1_palpites_negativos_usam_valor_absoluto():
    assert compare([0], [-5]) == [5]
    assert compare([-3], [2]) == [5]
    assert compare([-4], [-4]) == [0]


def test_r1_placares_zero_com_palpite_zero_acerta():
    assert compare([0, 0], [0, 0]) == [0, 0]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert compare([], []) == []


def test_r1_lista_de_um_elemento_acerto():
    assert compare([7], [7]) == [0]


def test_r1_lista_de_um_elemento_erro():
    assert compare([7], [9]) == [2]


def test_r1_resultado_mantem_mesmo_tamanho_das_entradas():
    game = [1, 2, 3, 4]
    guess = [4, 3, 2, 1]
    resultado = compare(game, guess)
    assert len(resultado) == len(game) == len(guess)


def test_r1_ordem_dos_indices_e_preservada():
    # Cada índice é independente: o resultado de i depende só de game[i] e guess[i]
    assert compare([1, 2, 3], [1, 5, 3]) == [0, 3, 0]
