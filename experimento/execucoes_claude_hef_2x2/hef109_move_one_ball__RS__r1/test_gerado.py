import pytest
from alvo import move_one_ball


# ---------------------------------------------------------------------------
# R1 — Rotações à direita de um array ordenado devem resultar em True
# ---------------------------------------------------------------------------

def test_r1_array_vazio_retorna_true():
    # Caminho: if len(arr)==0 -> return True
    assert move_one_ball([]) is True


def test_r1_exemplo_docstring_true():
    # Exemplo da especificação: 2 rotações à direita obtêm a ordem crescente
    assert move_one_ball([3, 4, 5, 1, 2]) is True


def test_r1_exemplo_docstring_false():
    # Exemplo da especificação: nenhuma rotação produz ordem crescente
    assert move_one_ball([3, 5, 4, 1, 2]) is False


def test_r1_array_ja_ordenado_retorna_true():
    # Zero rotações necessárias (min_index == 0)
    assert move_one_ball([1, 2, 3, 4, 5]) is True


def test_r1_array_ordenado_rotacionado_uma_posicao_true():
    # Rotação de 1 à direita: o último elemento vai para o início
    assert move_one_ball([5, 1, 2, 3, 4]) is True


def test_r1_array_ordenado_rotacionado_n_menos_1_true():
    # Rotação de N-1 posições (equivale a 1 rotação à esquerda)
    assert move_one_ball([2, 3, 4, 5, 1]) is True


def test_r1_rotacao_com_minimo_no_fim_true():
    # Mínimo na última posição -> min_index = N-1
    assert move_one_ball([4, 5, 6, 1, 2, 3]) is True


# ---------------------------------------------------------------------------
# R1 — Arrays que não são rotações de um array ordenado devem resultar em False
# ---------------------------------------------------------------------------

def test_r1_array_nao_rotacionavel_false():
    # Duas "quebras" de ordem: não é rotação de array crescente
    assert move_one_ball([1, 3, 2]) is False


def test_r1_array_decrescente_false():
    # Ordem totalmente invertida (para N>=3 não é rotação de crescente)
    assert move_one_ball([5, 4, 3, 2, 1]) is False


def test_r1_troca_de_dois_elementos_false():
    # Ordenado com dois elementos trocados
    assert move_one_ball([1, 2, 4, 3, 5]) is False


def test_r1_rotacao_com_elemento_fora_de_lugar_false():
    # Rotação válida de [1,2,3,4,5] com um elemento alterado
    assert move_one_ball([3, 4, 6, 1, 2]) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho
# ---------------------------------------------------------------------------

def test_r1_um_elemento_true():
    # N=1: sempre ordenado; min_index=0
    assert move_one_ball([7]) is True


def test_r1_dois_elementos_ordenados_true():
    assert move_one_ball([1, 2]) is True


def test_r1_dois_elementos_rotacionados_true():
    # [2,1] é rotação de [1,2]
    assert move_one_ball([2, 1]) is True


def test_r1_dois_elementos_invertidos_true():
    # Com 2 elementos, qualquer ordem é rotação válida de um array crescente
    assert move_one_ball([5, 3]) is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite de posição do mínimo (min_index)
# ---------------------------------------------------------------------------

def test_r1_minimo_na_primeira_posicao_true():
    # min_index == 0: laço de rotação não altera o array
    assert move_one_ball([1, 3, 5, 7]) is True


def test_r1_minimo_na_ultima_posicao_true():
    # min_index == N-1: my_arr = [min] + arr[0:N-1]
    assert move_one_ball([3, 5, 7, 1]) is True


def test_r1_minimo_no_meio_true():
    # min_index intermediário
    assert move_one_ball([6, 7, 1, 2, 3, 4, 5]) is True


def test_r1_minimo_no_meio_sem_ordem_circular_false():
    # Mínimo no meio, mas a sequência circular não é crescente
    assert move_one_ball([6, 1, 7, 2, 3, 4, 5]) is False


# ---------------------------------------------------------------------------
# R1 — Caminho do laço de comparação (retorno antecipado False na primeira divergência)
# ---------------------------------------------------------------------------

def test_r1_divergencia_no_primeiro_indice_false():
    # Primeiro elemento da rotação já difere do ordenado
    assert move_one_ball([2, 1, 3]) is False


def test_r1_divergencia_no_ultimo_indice_false():
    # Apenas o último elemento da rotação diverge
    assert move_one_ball([3, 4, 5, 2, 1]) is False


def test_r1_todas_as_posicoes_iguais_true():
    # Laço percorre o array inteiro sem divergência -> return True final
    assert move_one_ball([10, 20, 30, 40, 50]) is True


# ---------------------------------------------------------------------------
# R1 — Valores numéricos variados
# ---------------------------------------------------------------------------

def test_r1_negativos_rotacionados_true():
    assert move_one_ball([-1, 0, 1, -5, -4, -3, -2]) is False


def test_r1_negativos_ordenados_rotacionados_true():
    assert move_one_ball([-3, -2, -1, 0, 1]) is True


def test_r1_negativos_rotacionados_valido_true():
    # [-5,-4,-3,-2,-1] rotacionado de 2 posições à direita
    assert move_one_ball([-2, -1, -5, -4, -3]) is True


def test_r1_grandes_valores_rotacionados_true():
    assert move_one_ball([1000000, 2000000, 1, 2]) is True


def test_r1_zero_como_minimo_true():
    assert move_one_ball([2, 3, 0, 1]) is True
