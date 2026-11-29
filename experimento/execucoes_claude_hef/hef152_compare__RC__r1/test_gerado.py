import pytest
from alvo import compare


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_r1_exemplo_docstring_2():
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


# ---------------------------------------------------------------------------
# R1 - Acerto exato resulta em 0
# ---------------------------------------------------------------------------

def test_r1_acerto_exato_retorna_zero():
    assert compare([7], [7]) == [0]


def test_r1_todos_acertos_retornam_zeros():
    assert compare([3, 3, 3], [3, 3, 3]) == [0, 0, 0]


def test_r1_acerto_exato_com_zero():
    assert compare([0], [0]) == [0]


def test_r1_acerto_exato_com_negativos():
    assert compare([-5, -1], [-5, -1]) == [0, 0]


# ---------------------------------------------------------------------------
# R1 - Erro é o valor absoluto da diferença
# ---------------------------------------------------------------------------

def test_r1_erro_positivo_simples():
    assert compare([5], [2]) == [3]


def test_r1_erro_quando_palpite_maior_que_placar():
    assert compare([2], [5]) == [3]


def test_r1_erro_com_palpite_zero():
    assert compare([4], [0]) == [4]


def test_r1_erro_com_placar_zero():
    assert compare([0], [4]) == [4]


def test_r1_erro_com_palpite_negativo():
    assert compare([1], [-2]) == [3]


def test_r1_erro_com_placar_negativo():
    assert compare([-2], [1]) == [3]


def test_r1_erro_ambos_negativos():
    assert compare([-3], [-7]) == [4]
    assert compare([-7], [-3]) == [4]


def test_r1_erro_grande_valor():
    assert compare([1000], [-1000]) == [2000]


def test_r1_erro_diferenca_de_um():
    assert compare([10], [11]) == [1]
    assert compare([11], [10]) == [1]


# ---------------------------------------------------------------------------
# R1 - Mistura de acertos e erros na mesma lista (ramo do laço)
# ---------------------------------------------------------------------------

def test_r1_mistura_acertos_e_erros():
    assert compare([1, 2, 3], [1, 5, 3]) == [0, 3, 0]


def test_r1_primeiro_erro_depois_acertos():
    assert compare([1, 2, 3], [4, 2, 3]) == [3, 0, 0]


def test_r1_ultimo_erro_antes_acertos():
    assert compare([1, 2, 3], [1, 2, 9]) == [0, 0, 6]


# ---------------------------------------------------------------------------
# R1 - Casos de borda de tamanho (laço vazio e um único elemento)
# ---------------------------------------------------------------------------

def test_r1_listas_vazias_retornam_lista_vazia():
    assert compare([], []) == []


def test_r1_um_elemento_acerto():
    assert compare([9], [9]) == [0]


def test_r1_um_elemento_erro():
    assert compare([9], [8]) == [1]


def test_r1_tamanho_grande_com_padrao_conhecido():
    game = list(range(100))
    guess = list(range(100))
    assert compare(game, guess) == [0] * 100


def test_r1_tamanho_grande_com_erros_crescentes():
    game = [0] * 50
    guess = list(range(50))
    assert compare(game, guess) == list(range(50))


# ---------------------------------------------------------------------------
# R1 - Preserva a ordem e o tamanho da entrada
# ---------------------------------------------------------------------------

def test_r1_preserva_ordem_dos_indices():
    assert compare([10, 20, 30], [13, 20, 25]) == [3, 0, 5]


def test_r1_retorno_e_lista():
    resultado = compare([1, 2], [3, 4])
    assert isinstance(resultado, list)


def test_r1_tamanho_do_retorno_igual_ao_da_entrada():
    game = [1, 2, 3, 4]
    guess = [4, 3, 2, 1]
    assert len(compare(game, guess)) == len(game)


def test_r1_erro_nao_depende_da_direcao_da_diferenca():
    assert compare([8], [3]) == compare([3], [8]) == [5]


# ---------------------------------------------------------------------------
# R1 - Comprimentos diferentes (comportamento atual: zip trunca)
# ---------------------------------------------------------------------------

def test_r1_game_maior_que_guess_trunca_pelo_menor():
    assert compare([1, 2, 3, 4], [1, 2]) == [0, 0]


def test_r1_guess_maior_que_game_trunca_pelo_menor():
    assert compare([1, 2], [1, 2, 3, 4]) == [0, 0]


def test_r1_game_vazio_com_guess_nao_vazio():
    assert compare([], [1, 2, 3]) == []


def test_r1_guess_vazio_com_game_nao_vazio():
    assert compare([1, 2, 3], []) == []


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_em_game_levanta_type_error():
    with pytest.raises(TypeError):
        compare(None, [1, 2])


def test_r1_entrada_none_em_guess_levanta_type_error():
    with pytest.raises(TypeError):
        compare([1, 2], None)


def test_r1_elementos_nao_numericos_levantam_type_error():
    with pytest.raises(TypeError):
        compare(["a"], [1])


def test_r1_inteiro_em_vez_de_lista_levanta_type_error():
    with pytest.raises(TypeError):
        compare(5, [1])
