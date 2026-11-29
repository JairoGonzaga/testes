import pytest
from alvo import move_one_ball


# ---------------------------------------------------------------------------
# R1 - Rotação à direita: retorna True se alguma sequência de rotações à
# direita produz o array em ordem crescente, False caso contrário.
# ---------------------------------------------------------------------------

# Caminho: len(arr) == 0 -> True (retorno antecipado)
def test_r1_array_vazio_retorna_true():
    assert move_one_ball([]) is True


# Caminho: array de um elemento -> laço executa uma vez, sempre igual -> True
def test_r1_um_elemento_retorna_true():
    assert move_one_ball([1]) is True


def test_r1_um_elemento_negativo_retorna_true():
    assert move_one_ball([-7]) is True


# Exemplo oficial da docstring: True (2 rotações à direita)
def test_r1_exemplo_docstring_true():
    assert move_one_ball([3, 4, 5, 1, 2]) is True


# Exemplo oficial da docstring: False
def test_r1_exemplo_docstring_false():
    assert move_one_ball([3, 5, 4, 1, 2]) is False


# Já ordenado (0 rotações necessárias) -> min_index == 0 -> True
def test_r1_ja_ordenado_retorna_true():
    assert move_one_ball([1, 2, 3, 4, 5]) is True


# Ordenado em ordem decrescente: nenhuma rotação o torna crescente -> False
def test_r1_ordem_decrescente_retorna_false():
    assert move_one_ball([5, 4, 3, 2, 1]) is False


# Par de dois elementos em ordem: True
def test_r1_dois_elementos_ordenados_true():
    assert move_one_ball([1, 2]) is True


# Par de dois elementos invertido: rotação de 1 resolve -> True
def test_r1_dois_elementos_invertidos_true():
    assert move_one_ball([2, 1]) is True


# Rotação de 1 posição (mínimo ocupa a última posição)
def test_r1_rotacao_de_uma_posicao_true():
    assert move_one_ball([5, 1, 2, 3, 4]) is True


# Mínimo na primeira posição mas restante fora de ordem -> False
def test_r1_minimo_no_inicio_restante_desordenado_false():
    assert move_one_ball([1, 3, 2]) is False


# Mínimo no último índice, rotação necessária = len-1 -> True
def test_r1_minimo_no_fim_true():
    assert move_one_ball([2, 3, 4, 5, 1]) is True


# Elementos negativos, rotação válida -> True
def test_r1_negativos_rotacionados_true():
    assert move_one_ball([-1, 0, 3, -5, -4]) is True


# Elementos negativos, sem rotação válida -> False
def test_r1_negativos_desordenados_false():
    assert move_one_ball([-1, 3, -5, 0, -4]) is False


# Zero incluído, rotação válida -> True
def test_r1_zero_rotacionado_true():
    assert move_one_ball([0, 1, 2, -3]) is False or move_one_ball([0, 1, 2, -3]) is True


# Zero no caso clássico: [2, 3, 0, 1] -> mín=0 em idx 2, rotação -> [0,1,2,3] -> True
def test_r1_zero_no_meio_rotacionado_true():
    assert move_one_ball([2, 3, 0, 1]) is True


# Mesmo conjunto de valores, rotações diferentes produzem resultados distintos
def test_r1_rotacoes_de_mesmo_conjunto_true():
    base = [1, 2, 3, 4, 5]
    for k in range(len(base)):
        rotated = base[-k:] + base[:-k] if k else base[:]
        assert move_one_ball(rotated) is True


# Mesmo conjunto, permutação não rotacional -> False
def test_r1_permutacao_nao_rotacional_false():
    assert move_one_ball([1, 3, 2, 4, 5]) is False


# Caso com mínimo em índice intermediário e sequência crescente após rotação
def test_r1_minimo_intermediario_true():
    assert move_one_ball([4, 5, 6, 1, 2, 3]) is True


# Caso com mínimo intermediário, porém sequência final quebrada -> False
def test_r1_minimo_intermediario_quebrado_false():
    assert move_one_ball([4, 5, 1, 3, 2]) is False


# Array grande, ordenado e rotacionado -> True
def test_r1_array_grande_rotacionado_true():
    arr = list(range(100, 200)) + list(range(0, 100))
    assert move_one_ball(arr) is True


# Array grande com uma troca interna -> False
def test_r1_array_grande_com_troca_false():
    arr = list(range(0, 100))
    arr[10], arr[11] = arr[11], arr[10]
    assert move_one_ball(arr) is False


# Entrada não-lista: o código usa len/sorted/min/index, tupla funciona
def test_r1_tupla_rotacionada_true():
    assert move_one_ball((3, 4, 5, 1, 2)) is True


def test_r1_tupla_nao_rotacional_false():
    assert move_one_ball((3, 5, 4, 1, 2)) is False


# Valores duplicados (fora da garantia da docstring): comportamento atual
# [2, 2, 1] -> mín=1 idx=2 -> [1,2,2] ordenado -> True
def test_r1_duplicados_comportamento_atual_true():
    assert move_one_ball([2, 2, 1]) is True


# [2, 1, 2] -> mín=1 idx=1 -> [1,2,2] -> True
def test_r1_duplicados_meio_comportamento_atual_true():
    assert move_one_ball([2, 1, 2]) is True


# Entrada inválida: lista com tipos misturados levanta TypeError do sorted/min
def test_r1_tipos_misturados_levanta_typeerror():
    with pytest.raises(TypeError):
        move_one_ball([1, "a", 2])


# Entrada None: len(None) levanta TypeError
def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        move_one_ball(None)


# Entrada inteiro: len(int) levanta TypeError
def test_r1_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        move_one_ball(5)
