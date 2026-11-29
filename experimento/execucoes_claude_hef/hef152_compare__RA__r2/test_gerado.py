import pytest
from alvo import compare


# ---------------------------------------------------------------------------
# R1 — Para cada índice, retorna |score - guess| (0 se acertou).
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    # Exemplo literal da docstring
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_r1_exemplo_docstring_segundo():
    # Exemplo literal da docstring
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_r1_acerto_total_retorna_todos_zeros():
    assert compare([1, 2, 3], [1, 2, 3]) == [0, 0, 0]


def test_r1_erro_total_em_todos_os_indices():
    assert compare([1, 2, 3], [4, 5, 6]) == [3, 3, 3]


def test_r1_diferenca_absoluta_guess_maior_que_score():
    # guess > score: a diferença continua positiva
    assert compare([1], [10]) == [9]


def test_r1_diferenca_absoluta_guess_menor_que_score():
    # guess < score: a diferença continua positiva
    assert compare([10], [1]) == [9]


def test_r1_diferenca_absoluta_nao_negativa_em_ambos_os_sentidos():
    resultado = compare([5, 2], [2, 5])
    assert resultado == [3, 3]
    assert all(v >= 0 for v in resultado)


def test_r1_resultado_mesmo_tamanho_da_entrada():
    game = [1, 2, 3, 4]
    guess = [4, 3, 2, 1]
    assert len(compare(game, guess)) == len(game)


# ---------------------------------------------------------------------------
# R1 (valores-limite e casos especiais) — zero, negativos, sinais.
# ---------------------------------------------------------------------------

def test_r1_limite_zero_contra_zero_acerto():
    assert compare([0], [0]) == [0]


def test_r1_limite_zero_contra_positivo():
    assert compare([0], [5]) == [5]


def test_r1_limite_positivo_contra_zero():
    assert compare([5], [0]) == [5]


def test_r1_valores_negativos_acerto():
    assert compare([-3], [-3]) == [0]


def test_r1_valores_negativos_erro():
    assert compare([-3], [-1]) == [2]


def test_r1_sinais_opostos():
    # -2 vs 2 -> |-2 - 2| = 4
    assert compare([-2], [2]) == [4]


def test_r1_diferenca_de_um_no_limite():
    # Diferença mínima não nula
    assert compare([5], [6]) == [1]
    assert compare([6], [5]) == [1]


def test_r1_acerto_exato_versus_quase_acerto():
    # Garante que só diferença zero resulta em 0
    assert compare([4, 4], [4, 5]) == [0, 1]


# ---------------------------------------------------------------------------
# R1 (laço / caminhos) — listas vazias e comprimento 1.
# ---------------------------------------------------------------------------

def test_r1_listas_vazias_retornam_lista_vazia():
    assert compare([], []) == []


def test_r1_um_unico_elemento_acerto():
    assert compare([7], [7]) == [0]


def test_r1_um_unico_elemento_erro():
    assert compare([7], [2]) == [5]


def test_r1_grandes_valores():
    assert compare([1000000], [-1000000]) == [2000000]


# ---------------------------------------------------------------------------
# Entradas de tamanhos diferentes — comportamento atual (zip trunca).
# ---------------------------------------------------------------------------

def test_r1_game_mais_longo_que_guess_trunca_pelo_menor():
    # zip() para no menor iterável: o comportamento atual é truncar
    assert compare([1, 2, 3], [1]) == [0]


def test_r1_guess_mais_longo_que_game_trunca_pelo_menor():
    assert compare([1], [1, 2, 3]) == [0]


def test_r1_game_vazio_com_guess_nao_vazio_retorna_vazio():
    assert compare([], [1, 2]) == []


def test_r1_guess_vazio_com_game_nao_vazio_retorna_vazio():
    assert compare([1, 2], []) == []


# ---------------------------------------------------------------------------
# Entradas inválidas — comportamento atual do código.
# ---------------------------------------------------------------------------

def test_r1_entrada_none_em_game_levanta_typeerror():
    with pytest.raises(TypeError):
        compare(None, [1, 2])


def test_r1_entrada_none_em_guess_levanta_typeerror():
    with pytest.raises(TypeError):
        compare([1, 2], None)


def test_r1_elemento_nao_numerico_levanta_typeerror():
    with pytest.raises(TypeError):
        compare([1, "a"], [1, 2])
