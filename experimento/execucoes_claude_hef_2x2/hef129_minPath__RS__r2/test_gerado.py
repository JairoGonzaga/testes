import pytest
from alvo import minPath


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento de referência)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_grid_3x3_k3():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_exemplo_docstring_grid_3x3_k1():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 1) == [1]


# ---------------------------------------------------------------------------
# R1 - Padrão de saída: posições pares recebem 1, ímpares recebem o vizinho mínimo
# ---------------------------------------------------------------------------

def test_r1_k_zero_retorna_lista_vazia():
    # Laço for i in range(0) não executa: caminho vazio
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 0) == []


def test_r1_k_um_retorna_somente_um():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 1) == [1]


def test_r1_k_dois_retorna_um_e_valor_minimo_vizinho():
    grid = [[1, 2], [3, 4]]
    # vizinhos de 1 em (0,0): 2 (direita) e 3 (abaixo) -> val = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_k_tres_alterna_um_e_val():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_k_quatro_alterna_um_e_val():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 4) == [1, 2, 1, 2]


def test_r1_k_cinco_alterna_um_e_val():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 5) == [1, 2, 1, 2, 1]


def test_r1_tamanho_da_saida_igual_a_k():
    grid = [[1, 2], [3, 4]]
    for k in range(0, 10):
        assert len(minPath(grid, k)) == k


# ---------------------------------------------------------------------------
# Caminhos de vizinhança do valor 1 (cada if do código)
# ---------------------------------------------------------------------------

def test_r1_vizinho_minimo_quando_1_no_canto_superior_esquerdo():
    # i == 0 e j == 0: só vizinhos abaixo (i+1) e direita (j+1)
    grid = [[1, 9], [8, 7]]
    # vizinhos: 9 (direita), 8 (abaixo) -> val = 8
    assert minPath(grid, 2) == [1, 8]


def test_r1_vizinho_minimo_quando_1_no_canto_inferior_direito():
    # i == n-1 e j == n-1: só vizinhos acima e esquerda
    grid = [[9, 8], [7, 1]]
    # vizinhos: 8 (acima, grid[0][1]), 7 (esquerda, grid[1][0]) -> val = 7
    assert minPath(grid, 2) == [1, 7]


def test_r1_vizinho_minimo_quando_1_no_canto_superior_direito():
    # i == 0 e j == n-1: vizinhos esquerda e abaixo
    grid = [[9, 1], [5, 8]]
    # vizinhos: 9 (esquerda), 8 (abaixo) -> val = 8
    assert minPath(grid, 2) == [1, 8]


def test_r1_vizinho_minimo_quando_1_no_canto_inferior_esquerdo():
    # i == n-1 e j == 0: vizinhos acima e direita
    grid = [[9, 5], [1, 8]]
    # vizinhos: 9 (acima), 8 (direita) -> val = 8
    assert minPath(grid, 2) == [1, 8]


def test_r1_vizinho_minimo_quando_1_no_centro_quatro_vizinhos():
    # i e j no interior: todos os quatro vizinhos
    grid = [[9, 4, 8], [6, 1, 2], [7, 3, 5]]
    # vizinhos de 1: 4 (acima), 6 (esquerda), 2 (direita), 3 (abaixo) -> val = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_vizinho_minimo_centro_escolhe_menor_acima():
    grid = [[2, 9, 8], [7, 1, 6], [5, 4, 3]]
    # vizinhos: 9, 7, 6, 4 -> val = 4
    assert minPath(grid, 2) == [1, 4]


def test_r1_vizinho_minimo_centro_escolhe_menor_esquerda():
    grid = [[9, 8, 7], [2, 1, 6], [5, 4, 3]]
    # vizinhos: 8, 2, 6, 4 -> val = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_vizinho_minimo_centro_escolhe_menor_direita():
    grid = [[9, 8, 7], [6, 1, 2], [5, 4, 3]]
    # vizinhos: 8, 6, 2, 4 -> val = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_vizinho_minimo_centro_escolhe_menor_abaixo():
    grid = [[9, 8, 7], [6, 1, 5], [2, 4, 3]]
    # vizinhos: 8, 6, 5, 4 -> val = 4
    assert minPath(grid, 2) == [1, 4]


# ---------------------------------------------------------------------------
# Valores-limite do laço de busca (1 nas diferentes posições da grade)
# ---------------------------------------------------------------------------

def test_r1_grid_1x1_nao_tem_vizinhos_retorna_sentinela_n2_mais_1():
    # n = 1: nenhum vizinho, val permanece n*n + 1 = 2
    grid = [[1]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_grid_sem_1_usa_sentinela_n2_mais_1():
    # Sem 1 na grade, val = n*n + 1 (valor inalcançável em entrada válida)
    grid = [[2, 3], [4, 5]]
    assert minPath(grid, 2) == [1, 5]  # n*n+1 = 5


def test_r1_grid_2x2_valor_1_no_canto():
    grid = [[1, 4], [3, 2]]
    # vizinhos de 1: 4 (direita), 3 (abaixo) -> val = 3
    assert minPath(grid, 3) == [1, 3, 1]


def test_r1_grid_2x2_valor_1_no_canto_inferior_direito():
    grid = [[4, 3], [2, 1]]
    # vizinhos: 3 (acima), 2 (esquerda) -> val = 2
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_grid_maior_1_no_meio_da_borda():
    grid = [
        [10, 11, 12, 13],
        [14, 15, 16, 1],
        [17, 18, 19, 20],
        [21, 22, 23, 24],
    ]
    # 1 em (1,3): vizinhos 13 (acima), 16 (esquerda), 20 (abaixo) -> val = 13
    assert minPath(grid, 2) == [1, 13]


def test_r1_grid_4x4_valor_1_no_canto_superior_esquerdo():
    grid = [
        [1, 5, 9, 13],
        [2, 6, 10, 14],
        [3, 7, 11, 15],
        [4, 8, 12, 16],
    ]
    # vizinhos de 1: 5 (direita), 2 (abaixo) -> val = 2
    assert minPath(grid, 4) == [1, 2, 1, 2]


# ---------------------------------------------------------------------------
# Entradas de tamanho k variadas (limites de laço)
# ---------------------------------------------------------------------------

def test_r1_k_grande_mantem_padrao_alternado():
    grid = [[1, 2], [3, 4]]
    resultado = minPath(grid, 10)
    assert resultado == [1, 2, 1, 2, 1, 2, 1, 2, 1, 2]


def test_r1_k_negativo_retorna_lista_vazia():
    # range(negativo) é vazio: comportamento atual é lista vazia
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, -1) == []


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_grid_vazio_levanta_excecao_ou_retorna_sentinela():
    # n = 0: laços não executam; val = 1; k=2 gera [1, 1]
    assert minPath([], 2) == [1, 1]


def test_r1_grid_nao_quadrado_nao_quebra_no_caso_comum():
    # n = len(grid) = 2, mas linhas com tamanho 3: código usa apenas n
    grid = [[1, 2, 3], [4, 5, 6]]
    # 1 em (0,0): vizinhos grid[0][1]=2 e grid[1][0]=4 -> val = 2
    assert minPath(grid, 2) == [1, 2]


def test_r1_grid_none_levanta_type_error():
    with pytest.raises(TypeError):
        minPath(None, 3)


def test_r1_k_nao_inteiro_levanta_type_error():
    grid = [[1, 2], [3, 4]]
    with pytest.raises(TypeError):
        minPath(grid, "3")
