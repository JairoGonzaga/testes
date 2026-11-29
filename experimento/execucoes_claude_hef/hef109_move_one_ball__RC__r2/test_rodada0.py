import pytest
from alvo import move_one_ball


# ---------------------------------------------------------------------------
# R1 — Retorna True se alguma rotação à direita produz ordem não decrescente;
#      False caso contrário. Lista vazia retorna True.
# ---------------------------------------------------------------------------

# Caminho: len(arr) == 0 -> return True
def test_r1_lista_vazia_retorna_true():
    assert move_one_ball([]) is True


# Caminho: lista de um elemento -> já ordenada, sem rotação necessária
def test_r1_um_elemento_retorna_true():
    assert move_one_ball([1]) is True


def test_r1_um_elemento_negativo_retorna_true():
    assert move_one_ball([-7]) is True


def test_r1_um_elemento_zero_retorna_true():
    assert move_one_ball([0]) is True


# Caminho: arr já ordenada (min_index == 0, rotação identidade)
def test_r1_ja_ordenada_retorna_true():
    assert move_one_ball([1, 2, 3, 4, 5]) is True


# Caminho: rotação exemplo da docstring -> True
def test_r1_exemplo_docstring_rotacao_true():
    assert move_one_ball([3, 4, 5, 1, 2]) is True


# Caminho: exemplo da docstring -> False
def test_r1_exemplo_docstring_sem_rotacao_false():
    assert move_one_ball([3, 5, 4, 1, 2]) is False


# Caminho: min no fim (rotação de 1 posição à direita da ordenada)
def test_r1_menor_no_final_uma_rotacao_true():
    assert move_one_ball([2, 3, 4, 5, 1]) is True


# Caminho: min no índice 1 (rotação de N-1)
def test_r1_menor_no_indice_1_true():
    assert move_one_ball([5, 1, 2, 3, 4]) is True


# Caminho: dois elementos fora de ordem -> sempre rotacionável -> True
def test_r1_dois_elementos_invertidos_true():
    assert move_one_ball([2, 1]) is True


# Caminho: dois elementos em ordem -> True
def test_r1_dois_elementos_ordenados_true():
    assert move_one_ball([1, 2]) is True


# Caminho: três elementos, rotação válida
def test_r1_tres_elementos_rotacao_true():
    assert move_one_ball([3, 1, 2]) is True


# Caminho: três elementos, não rotacionável
def test_r1_tres_elementos_nao_rotacionavel_false():
    assert move_one_ball([1, 3, 2]) is False


# Caminho: divergência no primeiro laço (mismatch cedo) -> False
def test_r1_mismatch_no_inicio_false():
    assert move_one_ball([2, 1, 3, 4, 5]) is False


# Caminho: divergência apenas no último elemento -> False
def test_r1_mismatch_no_ultimo_elemento_false():
    assert move_one_ball([1, 2, 3, 5, 4]) is False


# Caminho: mesmo conjunto de elementos, sequência circular quebrada -> False
def test_r1_sequencia_circular_quebrada_false():
    assert move_one_ball([1, 3, 2, 4, 5]) is False


# Caminho: sequência com dois "degraus" de quebra -> False
def test_r1_duas_quebras_circulares_false():
    assert move_one_ball([2, 4, 1, 3, 5]) is False


# Caminho: maior elemento deslocado para o início, resto em ordem -> False
def test_r1_maior_no_inicio_false():
    assert move_one_ball([5, 1, 2, 3, 4]) is True  # rotação válida (controle)


def test_r1_maior_no_inicio_com_quebra_false():
    assert move_one_ball([5, 2, 3, 4, 1]) is False


# Valores-limite: menor e maior valores inteiros representáveis em Python-like
def test_r1_inteiros_grandes_rotacionados_true():
    assert move_one_ball([10**12, 10**12 + 1, -10**12]) is True


def test_r1_inteiros_grandes_nao_rotacionavel_false():
    assert move_one_ball([10**12, -10**12, 10**12 + 1]) is False


# Valores negativos


def test_r1_negativos_e_positivos_true():
    assert move_one_ball([0, 2, -3, -2, -1]) is True


# Lista grande, rotação válida
def test_r1_lista_grande_rotacionada_true():
    base = list(range(100))
    arr = base[37:] + base[:37]
    assert move_one_ball(arr) is True


# Lista grande, não rotacionável
def test_r1_lista_grande_nao_rotacionavel_false():
    arr = list(range(100))
    arr[10], arr[11] = arr[11], arr[10]
    assert move_one_ball(arr) is False


# Lista grande, ordenada
def test_r1_lista_grande_ordenada_true():
    assert move_one_ball(list(range(1000))) is True


# Retorno é estritamente booleano (tipo fixado)
def test_r1_retorno_e_bool_true():
    assert isinstance(move_one_ball([3, 4, 5, 1, 2]), bool)


def test_r1_retorno_e_bool_false():
    assert isinstance(move_one_ball([3, 5, 4, 1, 2]), bool)


# Não modifica a lista original (fixa comportamento de não-mutação)
def test_r1_nao_modifica_entrada_ordenada():
    arr = [1, 2, 3]
    move_one_ball(arr)
    assert arr == [1, 2, 3]


def test_r1_nao_modifica_entrada_rotacionada():
    arr = [3, 4, 5, 1, 2]
    move_one_ball(arr)
    assert arr == [3, 4, 5, 1, 2]


def test_r1_nao_modifica_entrada_falsa():
    arr = [3, 5, 4, 1, 2]
    move_one_ball(arr)
    assert arr == [3, 5, 4, 1, 2]


# Entrada inválida: None -> TypeError (len(None))
def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        move_one_ball(None)


# Entrada inválida: inteiro escalar -> TypeError
def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        move_one_ball(5)


# Entrada inválida: tipos não comparáveis -> TypeError
def test_r1_elementos_nao_comparaveis_levanta_typeerror():
    with pytest.raises(TypeError):
        move_one_ball([1, "a", 3])


# Tupla é aceita (sequência indexável) e produz resultado booleano
def test_r1_tupla_rotacionada_true():
    assert move_one_ball((3, 4, 5, 1, 2)) is True


def test_r1_tupla_nao_rotacionavel_false():
    assert move_one_ball((3, 5, 4, 1, 2)) is False


# Elementos float
def test_r1_floats_rotacionados_true():
    assert move_one_ball([2.5, 3.5, 1.5]) is True


def test_r1_floats_nao_rotacionavel_false():
    assert move_one_ball([1.5, 3.5, 2.5]) is False
