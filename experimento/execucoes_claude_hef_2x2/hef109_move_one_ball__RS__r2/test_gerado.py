import pytest
from alvo import move_one_ball


# ---------------------------------------------------------------------------
# R1 — Rotação à direita: retorna True se alguma sequência de right shifts
#      produz ordem não decrescente, False caso contrário.
# ---------------------------------------------------------------------------

# Caminho: len(arr) == 0 -> return True
def test_r1_lista_vazia_retorna_true():
    assert move_one_ball([]) is True


# Caminho: lista de um elemento -> já ordenada após 0 shifts
def test_r1_um_elemento_retorna_true():
    assert move_one_ball([1]) is True


# Caminho: lista já ordenada (0 shifts) -> True
def test_r1_ja_ordenada_retorna_true():
    assert move_one_ball([1, 2, 3, 4, 5]) is True


# Exemplo oficial da docstring: 2 right shifts necessários -> True
def test_r1_exemplo_docstring_true():
    assert move_one_ball([3, 4, 5, 1, 2]) is True


# Exemplo oficial da docstring: nenhuma rotação ordena -> False
def test_r1_exemplo_docstring_false():
    assert move_one_ball([3, 5, 4, 1, 2]) is False


# Caminho: min_index == 0 (slice arr[0:] + arr[0:0]) -> comparação direta
def test_r1_minimo_na_posicao_zero_ordenada_true():
    assert move_one_ball([1, 3, 2]) is False  # min já no índice 0, não ordenada
    assert move_one_ball([1, 2, 3]) is True


# Caminho: min_index no último índice -> rotação de 1 posição
def test_r1_minimo_no_ultimo_indice_true():
    assert move_one_ball([2, 3, 1]) is True


# Caminho: rotação de 1 posição que não ordena
def test_r1_minimo_no_ultimo_indice_false():
    assert move_one_ball([3, 2, 1]) is False


# Caminho: rotação em posição intermediária (min_index no meio)
def test_r1_minimo_no_meio_true():
    assert move_one_ball([4, 5, 1, 2, 3]) is True


def test_r1_minimo_no_meio_false():
    assert move_one_ball([4, 1, 3, 2, 5]) is False


# Valores-limite: lista de dois elementos
def test_r1_dois_elementos_ordenados_true():
    assert move_one_ball([1, 2]) is True


def test_r1_dois_elementos_rotacionados_true():
    assert move_one_ball([2, 1]) is True


# Valores-limite: lista de dois elementos com mesma estrutura em ordem decrescente
def test_r1_tres_elementos_decrescentes_false():
    assert move_one_ball([3, 2, 1]) is False


# Valores negativos (inteiros válidos, elementos únicos)
def test_r1_negativos_rotacionados_true():
    assert move_one_ball([-1, 0, -3, -2]) is False
    assert move_one_ball([-3, -2, -1, 0]) is True


def test_r1_negativos_rotacionados_false():
    assert move_one_ball([0, -2, -1, -3]) is False


# Valor zero e elemento único
def test_r1_zero_no_meio_true():
    assert move_one_ball([0, 1, 2, 3, -5]) is False
    assert move_one_ball([-5, 0, 1, 2, 3]) is True


# Sequência longa com rotação de muitas posições
def test_r1_rotacao_longa_true():
    arr = list(range(10, 20)) + list(range(0, 10))
    assert move_one_ball(arr) is True


def test_r1_rotacao_longa_false():
    arr = list(range(0, 5)) + [10, 9] + list(range(5, 10))
    assert move_one_ball(arr) is False


# Caminho do laço de comparação: primeira divergência em índice 0
def test_r1_divergencia_no_primeiro_elemento_false():
    assert move_one_ball([5, 1, 2, 3, 4]) is False


# Caminho do laço de comparação: divergência apenas no último elemento
def test_r1_divergencia_no_ultimo_elemento_false():
    assert move_one_ball([1, 2, 3, 5, 4]) is False


# Caminho do laço: todas as comparações passam (último índice incluído)
def test_r1_todas_comparacoes_passam_true():
    assert move_one_ball([2, 3, 4, 5, 1]) is True


# Entrada inválida: None não é uma lista; o código levanta TypeError em len()
def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        move_one_ball(None)


# Entrada inválida: inteiro escalar não suporta len()
def test_r1_entrada_escalar_levanta_typeerror():
    with pytest.raises(TypeError):
        move_one_ball(5)


# Entrada com tipos não comparáveis entre si -> TypeError em sorted()/min()
def test_r1_tipos_misturados_levanta_typeerror():
    with pytest.raises(TypeError):
        move_one_ball([1, "a", 2])


# Tupla: aceita sequência, mas arr[min_index:] + arr[0:min_index] concatena tuplas
def test_r1_tupla_ordenada_true():
    assert move_one_ball((3, 4, 5, 1, 2)) is True


def test_r1_tupla_nao_ordenada_false():
    assert move_one_ball((3, 5, 4, 1, 2)) is False
