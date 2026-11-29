import pytest
from alvo import compare


# R1 — Para cada índice, retorna 0 se o palpite acertou o placar,
#      senão o valor absoluto da diferença entre palpite e placar.


def test_r1_exemplo_1_da_docstring():
    # Exemplo fornecido na especificação
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_r1_exemplo_2_da_docstring():
    # Exemplo fornecido na especificação
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_r1_todos_os_palpites_corretos_retorna_zeros():
    assert compare([3, 7, 0, 12], [3, 7, 0, 12]) == [0, 0, 0, 0]


def test_r1_todos_os_palpites_errados():
    # Diferença absoluta em cada posição
    assert compare([1, 2, 3], [4, 0, 9]) == [3, 2, 6]


def test_r1_palpite_maior_que_placar_usa_valor_absoluto():
    assert compare([2], [10]) == [8]


def test_r1_palpite_menor_que_placar_usa_valor_absoluto():
    assert compare([10], [2]) == [8]


def test_r1_palpite_negativo_contra_placar_positivo():
    assert compare([5], [-5]) == [10]


def test_r1_placar_zero_e_palpite_zero_resultam_em_zero():
    assert compare([0], [0]) == [0]


def test_r1_placar_zero_e_palpite_diferente_de_zero():
    assert compare([0], [7]) == [7]


def test_r1_ambos_negativos_iguais_resultam_em_zero():
    assert compare([-4], [-4]) == [0]


def test_r1_ambos_negativos_diferentes():
    assert compare([-4], [-9]) == [5]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Arrays de mesmo comprimento (zero) -> resultado vazio
    assert compare([], []) == []


def test_r1_um_unico_elemento_correto():
    assert compare([42], [42]) == [0]


def test_r1_um_unico_elemento_errado():
    assert compare([42], [40]) == [2]


def test_r1_mistura_de_acertos_e_erros_preserva_posicao():
    assert compare([1, 9, 4, 7], [1, 3, 4, 0]) == [0, 6, 0, 7]


def test_r1_resultado_tem_mesmo_comprimento_da_entrada():
    game = [1, 2, 3, 4, 5]
    guess = [5, 4, 3, 2, 1]
    assert len(compare(game, guess)) == len(game)


def test_r1_nao_modifica_as_listas_de_entrada():
    game = [1, 2, 3]
    guess = [3, 2, 1]
    compare(game, guess)
    assert game == [1, 2, 3]
    assert guess == [3, 2, 1]


def test_r1_valores_grandes():
    assert compare([1000000], [999999]) == [1]
