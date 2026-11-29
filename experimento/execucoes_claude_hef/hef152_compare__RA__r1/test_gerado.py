import pytest
from alvo import compare


# ---------------------------------------------------------------------------
# R1 — Para cada índice, retorna |score - guess| (0 se acertou).
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_r1_exemplo_docstring_2():
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_r1_todos_acertos_retorna_zeros():
    assert compare([1, 2, 3], [1, 2, 3]) == [0, 0, 0]


def test_r1_todos_erros_retorna_diferencas_absolutas():
    assert compare([1, 2, 3], [4, 6, 0]) == [3, 4, 3]


def test_r1_diferenca_e_absoluta_guess_maior_que_score():
    assert compare([2], [9]) == [7]


def test_r1_diferenca_e_absoluta_score_maior_que_guess():
    assert compare([9], [2]) == [7]


def test_r1_resultado_e_sempre_nao_negativo():
    assert all(v >= 0 for v in compare([-5, 0, 5], [5, -3, -5]))


def test_r1_mesmo_tamanho_da_entrada_retorna_lista():
    resultado = compare([1, 2, 3, 4], [4, 3, 2, 1])
    assert isinstance(resultado, list)
    assert len(resultado) == 4


# ---------------------------------------------------------------------------
# R2 — Valores de acerto exato geram 0 (limite da igualdade).
# ---------------------------------------------------------------------------

def test_r2_acerto_exato_gera_zero():
    assert compare([7], [7]) == [0]


def test_r2_diferenca_de_um_nao_e_acerto():
    assert compare([7], [8]) == [1]
    assert compare([7], [6]) == [1]


def test_r2_acerto_com_zero():
    assert compare([0], [0]) == [0]


def test_r2_acerto_com_negativos():
    assert compare([-3], [-3]) == [0]


def test_r2_acerto_misto_no_mesmo_vetor():
    assert compare([1, 2, 3], [1, 5, 3]) == [0, 3, 0]


# ---------------------------------------------------------------------------
# R3 — Pareamento posicional (zip): cada índice compara apenas com o mesmo índice.
# ---------------------------------------------------------------------------

def test_r3_comparacao_e_posicional_nao_global():
    # Se fosse comparação com algum outro elemento, o resultado seria diferente.
    assert compare([1, 2, 3], [3, 2, 1]) == [2, 0, 2]


def test_r3_ordem_do_resultado_segue_ordem_da_entrada():
    assert compare([10, 20, 30], [12, 20, 25]) == [2, 0, 5]


# ---------------------------------------------------------------------------
# R4 — Comprimento: o código usa zip, então o resultado tem o tamanho do
# menor dos dois arrays (comportamento atual, fixado aqui).
# ---------------------------------------------------------------------------

def test_r4_game_mais_longo_trunca_no_tamanho_de_guess():
    assert compare([1, 2, 3, 4], [1, 2]) == [0, 0]


def test_r4_guess_mais_longo_trunca_no_tamanho_de_game():
    assert compare([1, 2], [1, 2, 3, 4]) == [0, 0]


def test_r4_listas_vazias_retornam_lista_vazia():
    assert compare([], []) == []


def test_r4_game_vazio_com_guess_nao_vazio_retorna_vazio():
    assert compare([], [1, 2, 3]) == []


def test_r4_guess_vazio_com_game_nao_vazio_retorna_vazio():
    assert compare([1, 2, 3], []) == []


# ---------------------------------------------------------------------------
# Entradas de tipo inválido / não numéricas (comportamento atual do código).
# ---------------------------------------------------------------------------

def test_entrada_none_em_game_levanta_typeerror():
    with pytest.raises(TypeError):
        compare(None, [1, 2])


def test_entrada_none_em_guess_levanta_typeerror():
    with pytest.raises(TypeError):
        compare([1, 2], None)


def test_entrada_elemento_nao_numerico_levanta_typeerror():
    with pytest.raises(TypeError):
        compare([1, "a"], [1, 2])


def test_entrada_elemento_nao_numerico_em_guess_levanta_typeerror():
    with pytest.raises(TypeError):
        compare([1, 2], [1, None])


def test_entrada_inteiro_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        compare(5, [1, 2])
