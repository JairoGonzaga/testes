import pytest
from alvo import minPath


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento de referência)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_grid_3x3_k3():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_exemplo_docstring_grid_3x3_k1():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 1) == [1]


# ---------------------------------------------------------------------------
# R1 — Caminho de tamanho k: o padrão alterna 1 (índice par) e val (índice ímpar)
# ---------------------------------------------------------------------------

def test_r1_k2_retorna_um_par_1_val():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    # vizinhos de 1 (linha 0, col 0): apenas 2 (direita) e 4 (abaixo) -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_k4_padrao_alternado():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 4) == [1, 2, 1, 2]


def test_r1_k5_padrao_alternado_termina_em_1():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 5) == [1, 2, 1, 2, 1]


# ---------------------------------------------------------------------------
# R1 — Valor de 1 em cada posição de canto/borda (ramos i!=0, j!=0, i!=n-1, j!=n-1)
# ---------------------------------------------------------------------------

def test_r1_um_no_canto_superior_esquerdo_so_vizinhos_direita_e_baixo():
    # 1 em (0,0): só existem vizinhos (0,1) e (1,0)
    grid = [[1, 9, 8], [7, 6, 5], [4, 3, 2]]
    # vizinhos: 9 (direita) e 7 (abaixo) -> min = 7
    assert minPath(grid, 2) == [1, 7]


def test_r1_um_no_canto_superior_direito():
    # 1 em (0,2): vizinhos (0,1) e (1,2)
    grid = [[9, 8, 1], [7, 6, 5], [4, 3, 2]]
    # vizinhos: 8 (esquerda) e 5 (abaixo) -> min = 5
    assert minPath(grid, 2) == [1, 5]


def test_r1_um_no_canto_inferior_esquerdo():
    # 1 em (2,0): vizinhos (1,0) e (2,1)
    grid = [[9, 8, 7], [6, 5, 4], [1, 3, 2]]
    # vizinhos: 6 (acima) e 3 (direita) -> min = 3
    assert minPath(grid, 2) == [1, 3]


def test_r1_um_no_canto_inferior_direito():
    # 1 em (2,2): vizinhos (1,2) e (2,1)
    grid = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
    # vizinhos: 4 (acima) e 2 (esquerda) -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_na_borda_superior_central():
    # 1 em (0,1): vizinhos (0,0), (0,2), (1,1)
    grid = [[9, 1, 8], [7, 6, 5], [4, 3, 2]]
    # vizinhos: 9, 8, 6 -> min = 6
    assert minPath(grid, 2) == [1, 6]


def test_r1_um_na_borda_inferior_central():
    # 1 em (2,1): vizinhos (1,1), (2,0), (2,2)
    grid = [[9, 8, 7], [6, 5, 4], [3, 1, 2]]
    # vizinhos: 5, 3, 2 -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_na_borda_esquerda_central():
    # 1 em (1,0): vizinhos (0,0), (2,0), (1,1)
    grid = [[9, 8, 7], [1, 6, 5], [4, 3, 2]]
    # vizinhos: 9, 4, 6 -> min = 4
    assert minPath(grid, 2) == [1, 4]


def test_r1_um_na_borda_direita_central():
    # 1 em (1,2): vizinhos (0,2), (2,2), (1,1)
    grid = [[9, 8, 7], [6, 5, 1], [4, 3, 2]]
    # vizinhos: 7, 2, 5 -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_no_centro_quatro_vizinhos():
    # 1 em (1,1): todos os quatro vizinhos
    grid = [[9, 8, 7], [6, 1, 5], [4, 3, 2]]
    # vizinhos: 8, 6, 3, 5 -> min = 3
    assert minPath(grid, 2) == [1, 3]


# ---------------------------------------------------------------------------
# R1 — Valor do vizinho mínimo (ramo de min com um único vizinho e com vários)
# ---------------------------------------------------------------------------

def test_r1_menor_vizinho_no_topo():
    grid = [[9, 8, 7], [6, 1, 5], [4, 3, 2]]
    # vizinho acima (8) é o menor entre 8,6,3,5? Não: menor é 3. Caso dedicado:
    grid2 = [[9, 2, 7], [6, 1, 5], [4, 8, 3]]
    # vizinhos: 2 (acima), 6 (esq), 8 (abaixo), 5 (dir) -> min = 2
    assert minPath(grid2, 2) == [1, 2]


def test_r1_menor_vizinho_na_esquerda():
    grid = [[9, 8, 7], [2, 1, 5], [4, 6, 3]]
    # vizinhos: 8 (acima), 2 (esq), 6 (abaixo), 5 (dir) -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_menor_vizinho_na_direita():
    grid = [[9, 8, 7], [6, 1, 2], [4, 5, 3]]
    # vizinhos: 8, 6, 5, 2 -> min = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_menor_vizinho_embaixo():
    grid = [[9, 8, 7], [6, 1, 5], [4, 2, 3]]
    # vizinhos: 8, 6, 2, 5 -> min = 2
    assert minPath(grid, 2) == [1, 2]


# ---------------------------------------------------------------------------
# R1 — Limites de k (valores-limite inferiores e superiores de laço)
# ---------------------------------------------------------------------------

def test_r1_k1_retorna_apenas_1():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 1) == [1]


def test_r1_k0_retorna_lista_vazia():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 0) == []


def test_r1_k_negativo_retorna_lista_vazia():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, -1) == []


def test_r1_k_grande_mantem_padrao():
    grid = [[1, 2], [3, 4]]
    resultado = minPath(grid, 10)
    assert len(resultado) == 10
    assert resultado == [1, 2] * 5


# ---------------------------------------------------------------------------
# R1 — Grids de tamanho variado (N >= 2)
# ---------------------------------------------------------------------------

def test_r1_grid_2x2():
    grid = [[1, 2], [3, 4]]
    # vizinhos de 1: 2 (direita), 3 (abaixo) -> min = 2
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_grid_4x4():
    grid = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]
    # vizinhos de 1: 2 (direita), 5 (abaixo) -> min = 2
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_grid_2x2_valor_1_no_canto_inferior_direito():
    grid = [[4, 3], [2, 1]]
    # vizinhos de 1: 3 (acima), 2 (esq) -> min = 2
    assert minPath(grid, 3) == [1, 2, 1]


# ---------------------------------------------------------------------------
# R1 — Ausência de 1 no grid (ramo onde val permanece N*N+1)
# ---------------------------------------------------------------------------

def test_r1_grid_sem_valor_1_usa_valor_sentinela():
    # Entrada fora da especificação; fixa o comportamento atual.
    grid = [[2, 3], [4, 5]]
    # val permanece n*n+1 = 5 -> padrão [1, 5, 1]
    assert minPath(grid, 3) == [1, 5, 1]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual observado)
# ---------------------------------------------------------------------------

def test_r1_grid_vazio_retorna_padrao_com_sentinela():
    # n = 0 -> val = 1; laço externo não executa; k elementos alternados
    assert minPath([], 3) == [1, 1, 1]


def test_r1_grid_vazio_com_k_zero():
    assert minPath([], 0) == []




def test_r1_grid_none_lanca_typeerror():
    with pytest.raises(TypeError):
        minPath(None, 2)


def test_r1_k_nao_inteiro_lanca_typeerror():
    grid = [[1, 2], [3, 4]]
    with pytest.raises(TypeError):
        minPath(grid, "3")


def test_r1_k_float_lanca_typeerror():
    grid = [[1, 2], [3, 4]]
    with pytest.raises(TypeError):
        minPath(grid, 2.0)
