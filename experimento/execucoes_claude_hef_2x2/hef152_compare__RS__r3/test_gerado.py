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
# R1 - Acerto exato gera 0 (ramo "chute correto")
# ---------------------------------------------------------------------------

def test_r1_acerto_exato_todos_zero():
    assert compare([7, 3, 0, -4], [7, 3, 0, -4]) == [0, 0, 0, 0]


def test_r1_acerto_exato_valor_unico_zero():
    assert compare([0], [0]) == [0]


def test_r1_acerto_exato_valores_grandes():
    assert compare([10**9], [10**9]) == [0]


# ---------------------------------------------------------------------------
# R1 - Erro gera o valor absoluto da diferenca (ramo "chute errado")
# ---------------------------------------------------------------------------

def test_r1_erro_positivo_diferenca_absoluta():
    # score > guess
    assert compare([5], [2]) == [3]


def test_r1_erro_guess_maior_que_score():
    # guess > score: a diferenca deve ser positiva (abs)
    assert compare([2], [5]) == [3]


def test_r1_erro_com_guess_negativo():
    assert compare([1], [-2]) == [3]


def test_r1_erro_com_score_negativo():
    assert compare([-3], [4]) == [7]


def test_r1_erro_ambos_negativos():
    assert compare([-5], [-2]) == [3]
    assert compare([-2], [-5]) == [3]


def test_r1_erro_diferenca_de_um():
    # valor-limite: menor erro nao nulo
    assert compare([3], [2]) == [1]
    assert compare([2], [3]) == [1]


def test_r1_erro_com_zero_em_um_dos_lados():
    assert compare([0], [5]) == [5]
    assert compare([5], [0]) == [5]


# ---------------------------------------------------------------------------
# R1 - Mistura de acertos e erros, preservando a ordem
# ---------------------------------------------------------------------------

def test_r1_mistura_acertos_e_erros_preserva_ordem():
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_r1_ordem_das_posicoes_e_mantida():
    assert compare([1, 9, 4], [5, 9, 1]) == [4, 0, 3]


def test_r1_resultado_independe_do_sinal_da_diferenca():
    # abs(x - y) == abs(y - x)
    game = [10, -3, 0, 8]
    guess = [4, 2, -7, 8]
    assert compare(game, guess) == [6, 5, 7, 0]
    assert compare(guess, game) == [6, 5, 7, 0]


# ---------------------------------------------------------------------------
# R1 - Casos de borda de tamanho (laco for sobre zip)
# ---------------------------------------------------------------------------

def test_r1_listas_vazias_retornam_lista_vazia():
    assert compare([], []) == []


def test_r1_lista_de_um_elemento_acerto():
    assert compare([42], [42]) == [0]


def test_r1_lista_de_um_elemento_erro():
    assert compare([42], [40]) == [2]


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    game = [1, 2, 3, 4, 5]
    guess = [5, 4, 3, 2, 1]
    resultado = compare(game, guess)
    assert len(resultado) == len(game) == len(guess)


def test_r1_retorno_e_lista():
    resultado = compare([1, 2], [1, 3])
    assert isinstance(resultado, list)


def test_r1_listas_de_tamanhos_diferentes_truncam_pelo_menor_zip():
    # Comportamento atual: zip() trunca pelo menor tamanho (nao ha validacao).
    assert compare([1, 2, 3], [1, 2]) == [0, 0]
    assert compare([1, 2], [1, 2, 3]) == [0, 0]


def test_r1_game_vazio_com_guess_nao_vazio_retorna_vazio():
    assert compare([], [1, 2, 3]) == []


def test_r1_guess_vazio_com_game_nao_vazio_retorna_vazio():
    assert compare([1, 2, 3], []) == []


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas (comportamento atual: sem validacao de tipos)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        compare(None, [1, 2])
    with pytest.raises(TypeError):
        compare([1, 2], None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        compare(["a"], [1])


def test_r1_elemento_misto_str_int_levanta_type_error():
    with pytest.raises(TypeError):
        compare([1], ["1"])


def test_r1_entrada_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        compare(5, [1, 2])
