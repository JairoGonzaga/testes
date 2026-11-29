import pytest
from alvo import compare


# ---------------------------------------------------------------------------
# R1 — Retorna lista do mesmo tamanho com |score - guess| por posição,
#      sendo 0 quando o palpite acerta.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primeiro():
    # Exemplo literal da docstring
    assert compare([1, 2, 3, 4, 5, 1], [1, 2, 3, 4, 2, -2]) == [0, 0, 0, 0, 3, 3]


def test_r1_exemplo_docstring_segundo():
    # Exemplo literal da docstring
    assert compare([0, 5, 0, 0, 0, 4], [4, 1, 1, 0, 0, -2]) == [4, 4, 1, 0, 0, 6]


def test_r1_retorna_lista():
    resultado = compare([1, 2], [1, 2])
    assert isinstance(resultado, list)


def test_r1_acerto_total_retorna_todos_zeros():
    assert compare([7, 8, 9], [7, 8, 9]) == [0, 0, 0]


def test_r1_erro_total_todos_diferentes():
    assert compare([1, 2, 3], [4, 5, 6]) == [3, 3, 3]


def test_r1_acerto_isolado_no_inicio():
    assert compare([5, 1, 2], [5, 9, 9]) == [0, 8, 7]


def test_r1_acerto_isolado_no_fim():
    assert compare([1, 2, 5], [9, 9, 5]) == [8, 7, 0]


def test_r1_acerto_isolado_no_meio():
    assert compare([1, 5, 3], [9, 5, 9]) == [8, 0, 6]


def test_r1_diferenca_sempre_absoluta_guess_maior():
    # guess > score: diferença positiva
    assert compare([1], [10]) == [9]


def test_r1_diferenca_sempre_absoluta_score_maior():
    # score > guess: diferença positiva (valor absoluto)
    assert compare([10], [1]) == [9]


def test_r1_diferenca_de_um():
    # Valor-limite: diferença mínima não nula
    assert compare([5], [6]) == [1]
    assert compare([6], [5]) == [1]


def test_r1_diferenca_zero_limite_inferior():
    # Valor-limite: 0 é o menor valor possível da saída
    assert compare([3], [3]) == [0]


def test_r1_palpites_negativos():
    assert compare([1, 2], [-1, -2]) == [2, 4]


def test_r1_scores_negativos_palpites_positivos():
    assert compare([-5, -3], [5, 3]) == [10, 6]


def test_r1_scores_e_palpites_negativos_mesmo_valor():
    assert compare([-4], [-4]) == [0]


def test_r1_zeros():
    assert compare([0, 0], [0, 0]) == [0, 0]


def test_r1_zero_contra_valor_positivo():
    assert compare([0], [7]) == [7]


def test_r1_zero_contra_valor_negativo():
    assert compare([0], [-7]) == [7]


def test_r1_valores_grandes():
    assert compare([1000000], [-1000000]) == [2000000]


def test_r1_lista_unitaria():
    assert compare([42], [42]) == [0]
    assert compare([42], [0]) == [42]


def test_r1_listas_vazias_retornam_lista_vazia():
    # Caso-limite de tamanho: laço não executa
    assert compare([], []) == []


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    game = [1, 2, 3, 4, 5, 6, 7]
    guess = [7, 6, 5, 4, 3, 2, 1]
    resultado = compare(game, guess)
    assert len(resultado) == len(game)


def test_r1_ordem_preservada():
    # Cada posição deve corresponder ao mesmo índice de entrada
    assert compare([10, 20, 30], [11, 18, 35]) == [1, 2, 5]


def test_r1_palpites_de_outro_tamanho_truncam_pelo_menor_zip_maior_palpites():
    # Comportamento atual: zip() para no menor iterável
    assert compare([1, 2, 3], [1, 2]) == [0, 0]


def test_r1_palpites_maiores_que_scores_truncam():
    # Comportamento atual: zip() para no menor iterável (scores menor)
    assert compare([1, 2], [1, 2, 3, 4]) == [0, 0]


def test_r1_game_vazio_com_guess_nao_vazio_retorna_vazio():
    # Comportamento atual: zip() com iterável vazio produz lista vazia
    assert compare([], [1, 2, 3]) == []


def test_r1_guess_vazio_com_game_nao_vazio_retorna_vazio():
    assert compare([1, 2, 3], []) == []


def test_r1_entrada_nao_modificada():
    game = [1, 2, 3]
    guess = [3, 2, 1]
    compare(game, guess)
    assert game == [1, 2, 3]
    assert guess == [3, 2, 1]


def test_r1_tuplas_como_entrada():
    # Comportamento atual: aceita qualquer iterável indexável/iterável
    assert compare((1, 2), (2, 2)) == [1, 0]


def test_r1_geradores_como_entrada():
    assert compare(iter([1, 2]), iter([3, 2])) == [2, 0]


def test_r1_floats_retornam_diferenca_absoluta():
    assert compare([1.5], [2.0]) == [0.5]


def test_r1_tipo_invalido_none_levanta_erro():
    # Comportamento atual: None não é iterável
    with pytest.raises(TypeError):
        compare(None, [1])


def test_r1_tipo_invalido_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        compare(5, [1])


def test_r1_elemento_nao_numerico_levanta_erro():
    # Comportamento atual: subtração entre str e int falha
    with pytest.raises(TypeError):
        compare(["a"], [1])
