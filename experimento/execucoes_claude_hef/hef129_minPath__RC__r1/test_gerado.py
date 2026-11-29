import pytest
from alvo import minPath


# ---------------------------------------------------------------------------
# R1 — Comportamento principal (exemplos da docstring e caminhos do código)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_k3():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_exemplo_docstring_k1():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 1) == [1]


def test_r1_retorna_lista_de_tamanho_k():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    for k in range(1, 8):
        assert len(minPath(grid, k)) == k


def test_r1_padrao_alternado_1_e_valor_minimo_vizinho():
    # Padrão: posições pares = 1, posições ímpares = val (menor vizinho de 1)
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 5) == [1, 2, 1, 2, 1]


# ---------------------------------------------------------------------------
# R1 — Caminhos de vizinhança (cada if do laço interno)
# ---------------------------------------------------------------------------

def test_r1_celula_1_no_canto_superior_esquerdo_sem_vizinho_superior_nem_esquerdo():
    # i == 0 e j == 0: só considera vizinhos baixo e direita
    grid = [[1, 7, 9], [3, 5, 6], [4, 8, 2]]
    # vizinhos: direita=7, baixo=3 -> min=3
    assert minPath(grid, 2) == [1, 3]


def test_r1_celula_1_no_canto_inferior_direito():
    # i == n-1 e j == n-1: considera vizinhos cima e esquerda
    grid = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
    # vizinhos: cima=4, esquerda=2 -> min=2
    assert minPath(grid, 2) == [1, 2]


def test_r1_celula_1_no_centro_considera_quatro_vizinhos():
    grid = [[9, 8, 7], [6, 1, 5], [4, 3, 2]]
    # vizinhos: cima=8, esquerda=6, baixo=3, direita=5 -> min=3
    assert minPath(grid, 2) == [1, 3]


def test_r1_celula_1_na_borda_superior_sem_vizinho_superior():
    grid = [[9, 1, 8], [3, 6, 5], [7, 4, 2]]
    # i==0: sem cima; vizinhos: esquerda=9, direita=8, baixo=6 -> min=6
    assert minPath(grid, 2) == [1, 6]


def test_r1_celula_1_na_borda_esquerda_sem_vizinho_esquerdo():
    grid = [[9, 8, 7], [1, 6, 5], [4, 3, 2]]
    # j==0: sem esquerda; vizinhos: cima=9, baixo=4, direita=6 -> min=4
    assert minPath(grid, 2) == [1, 4]


def test_r1_celula_1_na_borda_inferior_sem_vizinho_inferior():
    grid = [[9, 8, 7], [6, 5, 4], [3, 1, 2]]
    # i==n-1: sem baixo; vizinhos: cima=5, esquerda=3, direita=2 -> min=2
    assert minPath(grid, 2) == [1, 2]


def test_r1_celula_1_na_borda_direita_sem_vizinho_direito():
    grid = [[9, 8, 7], [6, 5, 1], [4, 3, 2]]
    # j==n-1: sem direita; vizinhos: cima=7, esquerda=5, baixo=2 -> min=2
    assert minPath(grid, 2) == [1, 2]


# ---------------------------------------------------------------------------
# R1 — Valor-limite de k
# ---------------------------------------------------------------------------

def test_r1_k_minimo_1_retorna_apenas_um_elemento():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 1) == [1]


def test_r1_k_2_alterna_1_e_vizinho_minimo():
    grid = [[1, 2], [3, 4]]
    # vizinhos de 1 (0,0): direita=2, baixo=3 -> min=2
    assert minPath(grid, 2) == [1, 2]


def test_r1_k_grande_mantem_padrao_alternado():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 10) == [1, 2, 1, 2, 1, 2, 1, 2, 1, 2]


# ---------------------------------------------------------------------------
# R1 — Grades pequenas (N = 2, limite inferior de N)
# ---------------------------------------------------------------------------

def test_r1_grade_2x2_canto_superior_esquerdo():
    grid = [[1, 4], [3, 2]]
    # vizinhos de 1: direita=4, baixo=3 -> min=3
    assert minPath(grid, 3) == [1, 3, 1]


def test_r1_grade_2x2_com_1_no_canto_inferior_direito():
    grid = [[4, 3], [2, 1]]
    # vizinhos de 1: cima=3, esquerda=2 -> min=2
    assert minPath(grid, 4) == [1, 2, 1, 2]


# ---------------------------------------------------------------------------
# R1 — Grades maiores
# ---------------------------------------------------------------------------

def test_r1_grade_4x4_com_1_no_meio():
    grid = [
        [16, 15, 14, 13],
        [12, 1, 10, 9],
        [8, 7, 6, 5],
        [4, 3, 2, 11],
    ]
    # vizinhos de 1 (1,1): cima=15, esquerda=12, baixo=7, direita=10 -> min=7
    assert minPath(grid, 3) == [1, 7, 1]


def test_r1_grade_5x5_com_1_no_canto_inferior_esquerdo():
    grid = [
        [25, 24, 23, 22, 21],
        [20, 19, 18, 17, 16],
        [15, 14, 13, 12, 11],
        [10, 9, 8, 7, 6],
        [1, 5, 4, 3, 2],
    ]
    # vizinhos de 1 (4,0): cima=10, direita=5 -> min=5
    assert minPath(grid, 2) == [1, 5]


# ---------------------------------------------------------------------------
# R1 — Comportamento com valores fora do padrão (1 ausente)
# ---------------------------------------------------------------------------

def test_r1_sem_valor_1_retorna_padrao_com_sentinela_n2_mais_1():
    # Sem o valor 1, nenhum if é acionado; val permanece n*n + 1
    grid = [[2, 3], [4, 5]]
    n = 2
    sentinela = n * n + 1  # 5
    assert minPath(grid, 4) == [1, sentinela, 1, sentinela]


def test_r1_sem_valor_1_k1_retorna_1():
    grid = [[2, 3], [4, 5]]
    assert minPath(grid, 1) == [1]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_k_zero_retorna_lista_vazia():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 0) == []


def test_r1_k_negativo_retorna_lista_vazia():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, -3) == []


def test_r1_grade_vazia_com_k_zero_retorna_lista_vazia():
    assert minPath([], 0) == []


def test_r1_grade_vazia_com_k_positivo_levanta_excecao():
    # n = 0, nenhum laço executa, val = 1; retorna [1, 1, ...]
    # Comportamento atual: não levanta exceção
    assert minPath([], 3) == [1, 1, 1]
