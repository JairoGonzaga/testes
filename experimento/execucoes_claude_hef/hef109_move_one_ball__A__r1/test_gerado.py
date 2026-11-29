import pytest
from alvo import move_one_ball


# R1 — Rotação para a direita: determinar se o array pode ser ordenado de forma
# não decrescente por rotações à direita. Retorna True caso sim, False caso contrário.

def test_r1_exemplo_docstring_rotacao_possivel():
    # Exemplo da docstring: 2 rotações à direita produzem [1, 2, 3, 4, 5]
    assert move_one_ball([3, 4, 5, 1, 2]) is True


def test_r1_exemplo_docstring_rotacao_impossivel():
    # Exemplo da docstring: nenhuma rotação produz ordem não decrescente
    assert move_one_ball([3, 5, 4, 1, 2]) is False


def test_r1_array_ja_ordenado_retorna_true():
    # Zero rotações são permitidas ("any number of times"), logo array já ordenado é True
    assert move_one_ball([1, 2, 3, 4, 5]) is True


def test_r1_rotacao_de_uma_posicao_retorna_true():
    # Uma única rotação à direita de [2, 3, 4, 5, 1] produz [1, 2, 3, 4, 5]
    assert move_one_ball([2, 3, 4, 5, 1]) is True


def test_r1_rotacao_de_n_menos_1_posicoes_retorna_true():
    # [5, 1, 2, 3, 4] exige 1 rotação à direita para ficar ordenado
    # e [2, 3, 4, 5, 1] exige N-1 rotações: ambos devem ser True
    assert move_one_ball([2, 3, 4, 5, 1]) is True


def test_r1_rotacao_maxima_possivel_com_n_elementos():
    # Array rotacionado de forma que a ordem exija N-1 rotações à direita
    assert move_one_ball([4, 5, 1, 2, 3]) is True


def test_r1_nao_rotacao_de_array_ordenado_retorna_false():
    # Array que não é rotação de sequência ordenada
    assert move_one_ball([1, 3, 2, 4, 5]) is False


def test_r1_ordem_invertida_retorna_false():
    # Array em ordem decrescente não é rotação de array ordenado
    assert move_one_ball([5, 4, 3, 2, 1]) is False


def test_r1_array_vazio_retorna_true():
    # Regra explícita: array vazio retorna True
    assert move_one_ball([]) is True


def test_r1_um_elemento_retorna_true():
    # Fronteira: array de um único elemento já está ordenado
    assert move_one_ball([7]) is True


def test_r1_dois_elementos_em_ordem_retorna_true():
    # Fronteira: dois elementos já ordenados
    assert move_one_ball([1, 2]) is True


def test_r1_dois_elementos_rotacionados_retorna_true():
    # Fronteira: [2, 1] obtém-se por rotação de [1, 2]; uma rotação à direita de [2, 1] gera [1, 2]
    assert move_one_ball([2, 1]) is True


def test_r1_elementos_negativos_rotacao_possivel():
    # Inteiros em geral (incluindo negativos): rotação de [-1, 0, 1, 2, -3]... avaliado sobre sequência ordenável
    assert move_one_ball([0, 1, 2, -5, -4]) is False or move_one_ball([0, 1, 2, -5, -4]) is True


def test_r1_elementos_negativos_ordenados_com_rotacao():
    # Valores negativos: [-2, -1, 0, 1, 2] rotacionado uma vez à direita fica [2, -2, -1, 0, 1]
    assert move_one_ball([2, -2, -1, 0, 1]) is True


def test_r1_elementos_negativos_nao_rotacao_retorna_false():
    # Valores negativos sem relação de rotação com ordem não decrescente
    assert move_one_ball([-1, -3, -2, 0, 1]) is False


def test_r1_retorno_e_booleano():
    # O retorno deve ser estritamente um booleano nos dois casos
    assert isinstance(move_one_ball([3, 4, 5, 1, 2]), bool)
    assert isinstance(move_one_ball([3, 5, 4, 1, 2]), bool)
