import pytest
from alvo import move_one_ball


# R1 — Rotação à direita: determinar se o array pode ser ordenado de forma não decrescente
# aplicando qualquer número de deslocamentos à direita (último elemento vai para o índice 0).


def test_r1_exemplo_docstring_retorna_true():
    # Exemplo da docstring: 2 deslocamentos à direita produzem [1, 2, 3, 4, 5]
    assert move_one_ball([3, 4, 5, 1, 2]) is True


def test_r1_exemplo_docstring_retorna_false():
    # Exemplo da docstring: nenhuma rotação produz ordem não decrescente
    assert move_one_ball([3, 5, 4, 1, 2]) is False


def test_r1_array_ja_ordenado_retorna_true():
    # Zero deslocamentos é permitido ("any number of times")
    assert move_one_ball([1, 2, 3, 4, 5]) is True


def test_r1_rotacao_completa_do_array_ordenado_retorna_true():
    # Ordenado após rotação de 0 a N-1 deslocamentos; caso de um único elemento como fronteira
    assert move_one_ball([5]) is True


def test_r1_rotacao_de_um_deslocamento_retorna_true():
    # Um único deslocamento à direita: [5, 1, 2, 3, 4] -> [4, 5, 1, 2, 3]? Não; usa-se [2, 3, 4, 1]
    # Caso: array ordenado rotacionado por exatamente 1 posição à esquerda equivale a 3 deslocamentos
    assert move_one_ball([2, 3, 4, 1]) is True


def test_r1_rotacao_de_um_deslocamento_a_direita_retorna_true():
    # [5, 1, 2, 3, 4] é [1, 2, 3, 4, 5] deslocado 1 posição à direita? Não: deslocando
    # [1,2,3,4,5] à direita uma vez resulta em [5,1,2,3,4]
    assert move_one_ball([5, 1, 2, 3, 4]) is True


def test_r1_array_vazio_retorna_true():
    # Regra explícita: array vazio retorna True
    assert move_one_ball([]) is True


def test_r1_dois_elementos_ordenados_retorna_true():
    # Fronteira mínima não trivial
    assert move_one_ball([1, 2]) is True


def test_r1_dois_elementos_rotacionados_retorna_true():
    # Um deslocamento à direita de [1, 2] resulta em [2, 1], que é rotação ordenável
    assert move_one_ball([2, 1]) is True


def test_r1_nao_rotacionavel_retorna_false():
    # Duas "quebras" na sequência circular impedem ordenação por rotação
    assert move_one_ball([1, 3, 2, 4]) is False


def test_r1_ordem_reversa_retorna_false():
    # Array decrescente com mais de dois elementos não é rotação de array ordenado
    assert move_one_ball([4, 3, 2, 1]) is False


def test_r1_ordem_reversa_de_tres_elementos_retorna_false():
    assert move_one_ball([3, 2, 1]) is False


def test_r1_rotacao_com_quebra_interna_retorna_false():
    # Rotação de [1, 2, 3, 4, 5] com um elemento fora de lugar no meio
    assert move_one_ball([4, 5, 2, 1, 3]) is False
