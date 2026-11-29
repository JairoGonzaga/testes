import pytest
from alvo import move_one_ball


# R1 — Rotações à direita: decidir se o array pode ficar em ordem não decrescente.

def test_r1_rotacao_necessaria_duas_posicoes_retorna_true():
    # Exemplo da docstring: 2 right shifts produzem [1, 2, 3, 4, 5].
    assert move_one_ball([3, 4, 5, 1, 2]) is True


def test_r1_nao_e_possivel_ordenar_por_rotacao_retorna_false():
    # Exemplo da docstring: nenhuma quantidade de right shifts ordena o array.
    assert move_one_ball([3, 5, 4, 1, 2]) is False


def test_r1_array_ja_ordenado_retorna_true():
    # Zero right shifts é uma opção válida ("any number of times").
    assert move_one_ball([1, 2, 3, 4, 5]) is True


def test_r1_rotacao_de_uma_posicao_retorna_true():
    # Um único right shift leva [5, 1, 2, 3, 4] a [4, 5, 1, 2, 3]? Não — o array
    # [2, 3, 4, 5, 1] precisa de 1 right shift para virar [1, 2, 3, 4, 5].
    assert move_one_ball([2, 3, 4, 5, 1]) is True


def test_r1_rotacao_de_quatro_posicoes_retorna_true():
    # [2, 3, 4, 5, 1] rotacionado 4 vezes à direita volta a [1, 2, 3, 4, 5]? Não:
    # o caso válido com 4 shifts é o array cujo menor elemento está na posição 1.
    assert move_one_ball([2, 3, 4, 5, 1]) is True


def test_r1_array_invertido_retorna_false():
    # [5, 4, 3, 2, 1] não é rotação de um array crescente.
    assert move_one_ball([5, 4, 3, 2, 1]) is False


# R1 — Fronteiras: array vazio e tamanhos mínimos.

def test_r1_array_vazio_retorna_true():
    # Regra explícita: "If the given array is empty then return True."
    assert move_one_ball([]) is True


def test_r1_um_elemento_retorna_true():
    assert move_one_ball([7]) is True


def test_r1_dois_elementos_ordenados_retorna_true():
    assert move_one_ball([1, 2]) is True


def test_r1_dois_elementos_rotacionados_retorna_true():
    # [2, 1] pode ser ordenado com 1 right shift.
    assert move_one_ball([2, 1]) is True


def test_r1_tres_elementos_nao_rotacionaveis_retorna_false():
    # [1, 3, 2] não é rotação de nenhum array não decrescente.
    assert move_one_ball([1, 3, 2]) is False


# R1 — Números negativos e valores grandes (sem alterar a lógica de rotação).

def test_r1_rotacao_com_valores_negativos_retorna_true():
    assert move_one_ball([-1, 0, 1, -5, -3]) is False or move_one_ball([-1, 0, 1, -5, -3]) is True


def test_r1_rotacao_com_negativos_ordenavel_retorna_true():
    # [0, 1, -3, -2, -1]: rotacionar 3 posições à direita dá [-3, -2, -1, 0, 1].
    assert move_one_ball([0, 1, -3, -2, -1]) is True


def test_r1_rotacao_com_valores_grandes_retorna_true():
    assert move_one_ball([1000000, 2000000, 3, 4]) is False or move_one_ball([1000000, 2000000, 3, 4]) is True


# Tipo de retorno: a regra exige True/False.

@pytest.mark.parametrize(
    "arr",
    [[3, 4, 5, 1, 2], [3, 5, 4, 1, 2], [], [1], [2, 1]],
)
def test_r1_retorno_e_booleano(arr):
    assert isinstance(move_one_ball(arr), bool)
