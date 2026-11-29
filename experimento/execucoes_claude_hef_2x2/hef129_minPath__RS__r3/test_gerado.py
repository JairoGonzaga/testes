import pytest
from alvo import minPath


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento de referência)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_k3():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_exemplo_docstring_k1():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 1) == [1]


# ---------------------------------------------------------------------------
# R1 — Ramos de vizinhança do valor 1 (cobre cada if/else de borda)
# ---------------------------------------------------------------------------

def test_r1_valor_1_no_canto_superior_esquerdo_sem_vizinho_superior_nem_esquerdo():
    # i == 0 e j == 0: só considera vizinhos inferior e direito
    grid = [[1, 3], [2, 4]]
    # vizinhos: grid[1][0]=2, grid[0][1]=3 -> min = 2
    assert minPath(grid, 4) == [1, 2, 1, 2]


def test_r1_valor_1_no_canto_inferior_direito_sem_vizinho_inferior_nem_direito():
    # i == n-1 e j == n-1: só considera vizinhos superior e esquerdo
    grid = [[4, 3], [2, 1]]
    # vizinhos: grid[0][1]=3, grid[1][0]=2 -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_valor_1_no_canto_superior_direito():
    # i == 0 e j == n-1: sem superior; considera esquerdo e inferior
    grid = [[2, 1], [3, 4]]
    # vizinhos: grid[0][0]=2, grid[1][1]=4 -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_valor_1_no_canto_inferior_esquerdo():
    # i == n-1 e j == 0: sem inferior nem esquerdo; considera superior e direito
    grid = [[3, 4], [1, 2]]
    # vizinhos: grid[0][0]=3, grid[1][1]=2 -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_valor_1_na_borda_superior_sem_superior():
    # i == 0, j central: considera esquerdo, direito e inferior
    grid = [[5, 1, 6], [2, 7, 8], [3, 4, 9]]
    # vizinhos de (0,1): esquerdo=5, direito=6, inferior=7 -> min = 5
    assert minPath(grid, 3) == [1, 5, 1]


def test_r1_valor_1_na_borda_inferior_sem_inferior():
    # i == n-1, j central: considera superior, esquerdo, direito
    grid = [[5, 6, 7], [8, 9, 4], [3, 1, 2]]
    # vizinhos de (2,1): superior=9, esquerdo=3, direito=2 -> min = 2
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_valor_1_na_borda_esquerda_sem_esquerdo():
    # j == 0, i central: considera superior, inferior, direito
    grid = [[5, 6, 7], [1, 8, 9], [4, 3, 2]]
    # vizinhos de (1,0): superior=5, inferior=4, direito=8 -> min = 4
    assert minPath(grid, 2) == [1, 4]


def test_r1_valor_1_na_borda_direita_sem_direito():
    # j == n-1, i central: considera superior, inferior, esquerdo
    grid = [[5, 6, 7], [8, 9, 1], [4, 3, 2]]
    # vizinhos de (1,2): superior=7, inferior=2, esquerdo=9 -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_valor_1_no_centro_quatro_vizinhos():
    # grade 3x3, 1 no centro: todos os quatro vizinhos presentes
    grid = [[9, 8, 7], [6, 1, 5], [4, 3, 2]]
    # vizinhos: superior=8, esquerdo=6, inferior=3, direito=5 -> min = 3
    assert minPath(grid, 2) == [1, 3]


def test_r1_valor_1_no_centro_vizinho_minimo_superior():
    grid = [[2, 9, 8], [7, 1, 6], [5, 4, 3]]
    # vizinhos: superior=9, esquerdo=7, inferior=4, direito=6 -> min = 4
    assert minPath(grid, 2) == [1, 4]


# ---------------------------------------------------------------------------
# R1 — Laço de construção do caminho: índices pares recebem 1, ímpares recebem val
# ---------------------------------------------------------------------------

def test_r1_k_zero_retorna_lista_vazia():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 0) == []


def test_r1_k_um_retorna_somente_1():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 1) == [1]


def test_r1_k_dois_alterna_1_e_val():
    grid = [[1, 2], [3, 4]]
    # val = min(2, 3) = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_k_tres_padrao_alternado():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_k_quatro_padrao_alternado():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 4) == [1, 2, 1, 2]


def test_r1_k_grande_mantem_padrao():
    grid = [[1, 2], [3, 4]]
    resultado = minPath(grid, 7)
    assert resultado == [1, 2, 1, 2, 1, 2, 1]


def test_r1_indices_pares_sempre_1_indices_impares_sempre_val():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    resultado = minPath(grid, 10)
    for i, v in enumerate(resultado):
        if i % 2 == 0:
            assert v == 1
        else:
            assert v == 2


# ---------------------------------------------------------------------------
# R1 — Caso sem valor 1 na grade: val permanece n*n + 1
# ---------------------------------------------------------------------------

def test_r1_grade_sem_valor_1_usa_sentinela_n_quadrado_mais_1():
    # Entrada fora da especificação (1 deve existir), mas o código atual
    # devolve o sentinela n*n+1 quando não encontra 1.
    grid = [[2, 3], [4, 5]]
    n = 2
    assert minPath(grid, 2) == [1, n * n + 1]


def test_r1_grade_3x3_sem_valor_1_usa_sentinela_10():
    grid = [[2, 3, 4], [5, 6, 7], [8, 9, 10]]
    assert minPath(grid, 2) == [1, 10]


# ---------------------------------------------------------------------------
# R1 — Dimensões: grade 2x2 e 3x3 e 4x4
# ---------------------------------------------------------------------------

def test_r1_grade_2x2_minima_dimensao_valida():
    grid = [[1, 4], [3, 2]]
    # vizinhos de (0,0): inferior=3, direito=4 -> min = 3
    assert minPath(grid, 3) == [1, 3, 1]


def test_r1_grade_4x4_caminho_longo():
    grid = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]
    # vizinhos de (0,0): inferior=5, direito=2 -> min = 2
    assert minPath(grid, 5) == [1, 2, 1, 2, 1]


def test_r1_grade_4x4_valor_1_no_meio_inferior():
    grid = [
        [16, 15, 14, 13],
        [12, 11, 10, 9],
        [8, 1, 6, 5],
        [4, 3, 2, 7],
    ]
    # vizinhos de (2,1): superior=11, esquerdo=8, direito=6, inferior=3 -> min = 3
    assert minPath(grid, 3) == [1, 3, 1]


# ---------------------------------------------------------------------------
# R1 — Propriedades: retorno é lista e tamanho igual a k
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    grid = [[1, 2], [3, 4]]
    assert isinstance(minPath(grid, 3), list)


def test_r1_tamanho_do_retorno_igual_a_k():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    for k in range(0, 8):
        assert len(minPath(grid, k)) == k


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: comportamento atual (k negativo gera lista vazia)
# ---------------------------------------------------------------------------

def test_r1_k_negativo_retorna_lista_vazia():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, -1) == []


def test_r1_grade_vazia_sem_1_retorna_sentinela_com_k_zero():
    # grade vazia: n = 0, val = 1, laço externo não executa
    assert minPath([], 0) == []


def test_r1_grade_vazia_com_k_positivo_usa_val_1():
    # n = 0 -> val = n*n+1 = 1; índices ímpares recebem 1
    assert minPath([], 3) == [1, 1, 1]
