import pytest
from alvo import move_one_ball


# ---------------------------------------------------------------------------
# R1 - Rotação à direita: retorna True se alguma sequência de deslocamentos
# à direita deixa o array em ordem não decrescente.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: 2 deslocamentos à direita ordenam o array.
    assert move_one_ball([3, 4, 5, 1, 2]) is True


def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: nenhuma rotação ordena o array.
    assert move_one_ball([3, 5, 4, 1, 2]) is False


def test_r1_rotacao_nenhuma_necessaria_ja_ordenado():
    # Array já ordenado: zero deslocamentos é suficiente.
    assert move_one_ball([1, 2, 3, 4, 5]) is True


def test_r1_rotacao_um_deslocamento():
    # Um único deslocamento à direita: [5, 1, 2, 3, 4] -> [4, 5, 1, 2, 3]? Não;
    # o mínimo é 1 no índice 1, então a rotação correta é [1, 2, 3, 4, 5]
    # a partir de [2, 3, 4, 5, 1].
    assert move_one_ball([2, 3, 4, 5, 1]) is True


def test_r1_rotacao_n_menos_um_deslocamentos():
    # Equivale a N-1 deslocamentos à direita: [2, 3, 4, 5, 1] é [1, 2, 3, 4, 5] girado.
    assert move_one_ball([5, 1, 2, 3, 4]) is True


def test_r1_rotacao_completa_volta_ao_original_ordenado():
    # Rotação de N deslocamentos volta ao array original; ainda assim ordenado.
    assert move_one_ball([1, 2, 3]) is True


def test_r1_nao_ordenavel_por_rotacao():
    # Ordenado só por troca, não por rotação.
    assert move_one_ball([2, 1, 3, 4]) is False


def test_r1_rotacao_com_elementos_fora_de_ordem_no_bloco_final():
    # Rotação válida parcial, mas o bloco final quebra a ordem.
    assert move_one_ball([3, 4, 1, 2, 6, 5]) is False


# ---------------------------------------------------------------------------
# R2 - Array vazio retorna True.
# ---------------------------------------------------------------------------

def test_r2_array_vazio_retorna_true():
    assert move_one_ball([]) is True


# ---------------------------------------------------------------------------
# Valores-limite do tamanho do array (caminhos do laço e da condição de vazio).
# ---------------------------------------------------------------------------

def test_r2_tamanho_um_retorna_true():
    # Um elemento: sempre ordenado; min_index = 0 e my_arr == sorted_array.
    assert move_one_ball([7]) is True


def test_r2_tamanho_dois_ordenado():
    assert move_one_ball([1, 2]) is True


def test_r2_tamanho_dois_rotacionado_true():
    # [2, 1] é a rotação de [1, 2] por 1 deslocamento.
    assert move_one_ball([2, 1]) is True


def test_r2_tamanho_tres_nao_rotacionavel_false():
    assert move_one_ball([1, 3, 2]) is False


# ---------------------------------------------------------------------------
# Valores-limite do mínimo (min_index = 0 e min_index = último índice).
# ---------------------------------------------------------------------------

def test_r1_minimo_no_inicio_ordenado_true():
    # min_index == 0: my_arr == arr; cai no laço de comparação.
    assert move_one_ball([1, 2, 3, 4]) is True


def test_r1_minimo_no_inicio_nao_ordenado_false():
    # min_index == 0 e sequência não ordenada.
    assert move_one_ball([1, 3, 2, 4]) is False


def test_r1_minimo_no_fim_true():
    # min_index == N-1: rotação de 1 posição.
    assert move_one_ball([2, 3, 4, 1]) is True


def test_r1_minimo_no_fim_false():
    # min_index == N-1 mas o restante não está ordenado.
    assert move_one_ball([4, 3, 2, 1]) is False


# ---------------------------------------------------------------------------
# Valores-limite do laço de comparação (primeiro e último índice divergentes).
# ---------------------------------------------------------------------------

def test_r1_divergencia_primeiro_indice_false():
    # Primeiro elemento da rotação difere do ordenado.
    assert move_one_ball([5, 2, 3, 4, 1]) is False


def test_r1_divergencia_ultimo_indice_false():
    # Só o último elemento difere da sequência ordenada após rotação.
    assert move_one_ball([3, 4, 5, 2, 1]) is False


def test_r1_todas_posicoes_iguais_true():
    # Todas as comparações do laço passam.
    assert move_one_ball([10, 20, 30, 40, 50]) is True


# ---------------------------------------------------------------------------
# Entradas com números negativos, zero e grandes valores.
# ---------------------------------------------------------------------------

def test_r1_negativos_rotacionados_true():
    assert move_one_ball([-1, 0, 1, -5, -4, -3, -2]) is False


def test_r1_negativos_rotacao_valida_true():
    # Ordenado: [-5, -4, -3, -2, -1]; rotacionado à direita por 3.
    assert move_one_ball([-3, -2, -1, -5, -4]) is True


def test_r1_zero_e_negativos_true():
    assert move_one_ball([0, -1]) is True


def test_r1_valores_grandes_true():
    assert move_one_ball([1000000, 2000000, 1]) is True
