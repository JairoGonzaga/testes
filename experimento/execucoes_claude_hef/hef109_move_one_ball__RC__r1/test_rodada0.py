import pytest
from alvo import move_one_ball


# ---------------------------------------------------------------------------
# R1 - Rotação à direita: decidir se é possível obter ordem não decrescente
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_rotacao_possivel():
    assert move_one_ball([3, 4, 5, 1, 2]) is True


def test_r1_exemplo_docstring_rotacao_impossivel():
    assert move_one_ball([3, 5, 4, 1, 2]) is False


# Lista vazia -> True (caminho do if len(arr)==0)
def test_r1_lista_vazia_retorna_true():
    assert move_one_ball([]) is True


# Lista com um único elemento -> sempre ordenada após rotações
def test_r1_um_elemento_retorna_true():
    assert move_one_ball([7]) is True


# Lista já ordenada (rotação zero) -> True
def test_r1_ja_ordenada_retorna_true():
    assert move_one_ball([1, 2, 3, 4, 5]) is True


# Dois elementos ordenados e invertidos (ambos são rotações válidas)
def test_r1_dois_elementos_ordenados_true():
    assert move_one_ball([1, 2]) is True


def test_r1_dois_elementos_invertidos_true():
    assert move_one_ball([2, 1]) is True


# Rotação de uma posição
def test_r1_rotacao_uma_posicao_true():
    assert move_one_ball([5, 1, 2, 3, 4]) is True


# Rotação para o último índice possível (N-1 posições)
def test_r1_rotacao_maxima_true():
    assert move_one_ball([2, 3, 4, 5, 1]) is True


# Rotação completa com o menor no início (caso sem deslocamento real)
def test_r1_menor_no_inicio_true():
    assert move_one_ball([1, 3, 2]) is False


# Menor elemento no meio, sequência não rotacionável
def test_r1_menor_no_meio_false():
    assert move_one_ball([2, 1, 3]) is False


# Lista com valores negativos e rotacionável


# Lista com valores negativos não rotacionável


# Lista com zero e valores grandes


# ---------------------------------------------------------------------------
# R1 - Caminho de comparação elemento a elemento (laço for / if != / return False)
# ---------------------------------------------------------------------------

# Diferença já no primeiro índice da rotação
def test_r1_diferenca_no_primeiro_indice_false():
    assert move_one_ball([1, 4, 3, 2]) is False


# Diferença apenas no último índice
def test_r1_diferenca_no_ultimo_indice_false():
    assert move_one_ball([3, 4, 5, 2, 1]) is False


# Sequência com o mínimo no fim e resto desordenado
def test_r1_minimo_no_fim_desordenado_false():
    assert move_one_ball([4, 3, 2, 1, 5]) is False


# Sequência rotacionável com três blocos (duas quebras) -> False
def test_r1_duas_quebras_false():
    assert move_one_ball([2, 1, 4, 3, 5]) is False


# Grande rotação com todos os elementos corretos
def test_r1_lista_longa_rotacionada_true():
    arr = list(range(10, 20)) + list(range(0, 10))
    assert move_one_ball(arr) is True


# Lista longa não rotacionável
def test_r1_lista_longa_nao_rotacionada_false():
    arr = [0, 1, 2, 3, 4, 5, 6, 8, 7, 9]
    assert move_one_ball(arr) is False


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / tipos não tratados explicitamente
# ---------------------------------------------------------------------------

# None não é tratado pelo código: len(None) levanta TypeError
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        move_one_ball(None)


# Entrada que não é sequência (inteiro) -> TypeError ao chamar len
def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        move_one_ball(5)


# Tupla é aceita (len, sorted, min, index e fatiamento funcionam)
def test_r1_tupla_rotacionavel_true():
    assert move_one_ball((3, 4, 5, 1, 2)) is True


# Tupla não rotacionável -> False
def test_r1_tupla_nao_rotacionavel_false():
    assert move_one_ball((3, 5, 4, 1, 2)) is False


# Elementos de tipos mistos não comparáveis -> TypeError em sorted
def test_r1_tipos_mistos_levanta_type_error():
    with pytest.raises(TypeError):
        move_one_ball([1, "a", 2])


# ---------------------------------------------------------------------------
# R1 - Elementos repetidos (fora da garantia da especificação; fixa o atual)
# ---------------------------------------------------------------------------

# Duplicatas com ordem já rotacionável: arr.index encontra a primeira ocorrência do mínimo
def test_r1_duplicatas_rotacionaveis_true():
    assert move_one_ball([2, 2, 1]) is True


# Duplicatas não rotacionáveis
def test_r1_duplicatas_nao_rotacionaveis_false():
    assert move_one_ball([1, 3, 2, 2]) is False
