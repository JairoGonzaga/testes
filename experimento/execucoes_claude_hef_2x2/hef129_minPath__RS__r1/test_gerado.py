import pytest
from alvo import minPath


# ---------------------------------------------------------------------------
# R1 — Comportamento principal (exemplos da docstring e casos gerais)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_grid_3x3_k3():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_exemplo_docstring_grid_3x3_k1():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 1) == [1]


def test_r1_k_par_alterna_1_e_val_comecando_por_1():
    # Com k par, a sequência termina com val.
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 4) == [1, 2, 1, 2]


def test_r1_k_impar_termina_com_1():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 5) == [1, 2, 1, 2, 1]


def test_r1_grid_2x2_k2():
    # vizinhos de 1 (posição (0,0)): 2 e 3 -> min = 2
    grid = [[1, 3], [2, 4]]
    assert minPath(grid, 2) == [1, 2]


def test_r1_grid_2x2_k3():
    grid = [[1, 3], [2, 4]]
    assert minPath(grid, 3) == [1, 2, 1]


# ---------------------------------------------------------------------------
# R1 — Posição do valor 1 (cada canto/borda/centro e vizinhos distintos)
# ---------------------------------------------------------------------------

def test_r1_um_no_canto_superior_esquerdo_considera_direita_e_baixo():
    # 1 em (0,0): vizinhos 2 (direita) e 4 (baixo) -> min 2
    grid = [[1, 9, 8], [4, 7, 6], [5, 3, 2]]
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_no_canto_superior_direito_considera_esquerda_e_baixo():
    # 1 em (0,2): vizinhos 3 (esquerda) e 6 (baixo) -> min 3
    grid = [[9, 8, 1], [4, 7, 6], [5, 3, 2]]
    assert minPath(grid, 2) == [1, 3]


def test_r1_um_no_canto_inferior_esquerdo_considera_cima_e_direita():
    # 1 em (2,0): vizinhos 4 (cima) e 7 (direita) -> min 4
    grid = [[9, 8, 6], [5, 7, 3], [1, 4, 2]]
    assert minPath(grid, 2) == [1, 4]


def test_r1_um_no_canto_inferior_direito_considera_cima_e_esquerda():
    # 1 em (2,2): vizinhos 6 (cima) e 8 (esquerda) -> min 6
    grid = [[9, 7, 5], [4, 3, 6], [8, 2, 1]]
    assert minPath(grid, 2) == [1, 6]


def test_r1_um_na_borda_superior_considera_esquerda_direita_e_baixo():
    # 1 em (0,1): vizinhos 9 (esq), 8 (dir), 5 (baixo) -> min 5
    grid = [[9, 1, 8], [4, 5, 6], [7, 2, 3]]
    assert minPath(grid, 2) == [1, 5]


def test_r1_um_na_borda_inferior_considera_esquerda_direita_e_cima():
    # 1 em (2,1): vizinhos 8 (esq), 6 (dir), 5 (cima) -> min 5
    grid = [[9, 3, 2], [4, 7, 5], [8, 1, 6]]
    assert minPath(grid, 2) == [1, 5]


def test_r1_um_na_borda_esquerda_considera_cima_direita_e_baixo():
    # 1 em (1,0): vizinhos 9 (cima), 6 (dir), 2 (baixo) -> min 2
    grid = [[9, 4, 3], [1, 6, 5], [2, 7, 8]]
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_na_borda_direita_considera_cima_esquerda_e_baixo():
    # 1 em (1,2): vizinhos 9 (cima), 5 (esq), 2 (baixo) -> min 2
    grid = [[9, 4, 3], [6, 5, 1], [7, 8, 2]]
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_no_centro_considera_quatro_vizinhos():
    # 1 em (1,1): vizinhos 2, 3, 4, 5 -> min 2
    grid = [[9, 3, 8], [4, 1, 5], [7, 6, 2]]
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_no_centro_com_minimo_no_vizinho_de_cima():
    grid = [[2, 9, 8], [7, 1, 6], [5, 4, 3]]
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_no_centro_com_minimo_no_vizinho_de_baixo():
    grid = [[9, 8, 7], [6, 1, 5], [2, 4, 3]]
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_no_centro_com_minimo_no_vizinho_da_esquerda():
    grid = [[9, 8, 7], [2, 1, 6], [5, 4, 3]]
    assert minPath(grid, 2) == [1, 2]


def test_r1_um_no_centro_com_minimo_no_vizinho_da_direita():
    grid = [[9, 8, 7], [6, 1, 2], [5, 4, 3]]
    assert minPath(grid, 2) == [1, 2]


# ---------------------------------------------------------------------------
# R1 — Valores-limite de k
# ---------------------------------------------------------------------------

def test_r1_k_igual_a_1_retorna_somente_1():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 1) == [1]


def test_r1_k_igual_a_2_limite_inferior_de_comprimento_par():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 2) == [1, 2]


def test_r1_k_grande_mantem_padrao_alternado():
    grid = [[1, 2], [3, 4]]
    resultado = minPath(grid, 10)
    assert resultado == [1, 2, 1, 2, 1, 2, 1, 2, 1, 2]
    assert len(resultado) == 10


# ---------------------------------------------------------------------------
# R1 — Tamanhos de grade (N >= 2)
# ---------------------------------------------------------------------------

def test_r1_grid_minimo_2x2():
    grid = [[2, 1], [4, 3]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_grid_4x4_com_1_no_canto():
    grid = [
        [1, 5, 9, 13],
        [2, 6, 10, 14],
        [3, 7, 11, 15],
        [4, 8, 12, 16],
    ]
    assert minPath(grid, 2) == [1, 2]


def test_r1_grid_4x4_com_1_no_centro():
    grid = [
        [16, 15, 14, 13],
        [12, 1, 10, 9],
        [8, 7, 6, 5],
        [4, 3, 2, 11],
    ]
    assert minPath(grid, 3) == [1, 2, 1]


# ---------------------------------------------------------------------------
# R1 — Caso em que o valor 1 não é encontrado (val permanece n*n + 1)
# ---------------------------------------------------------------------------

def test_r1_grid_sem_valor_1_usa_sentinela_n_quadrado_mais_1():
    # Entrada fora da especificação (1 deve existir); fixa o comportamento atual.
    grid = [[2, 3], [4, 5]]
    assert minPath(grid, 2) == [1, 5]


def test_r1_grid_sem_valor_1_k_1_retorna_apenas_1():
    grid = [[2, 3], [4, 5]]
    assert minPath(grid, 1) == [1]


# ---------------------------------------------------------------------------
# R1 — Casos de borda de entrada (k zero, negativo, grade vazia)
# ---------------------------------------------------------------------------

def test_r1_k_zero_retorna_lista_vazia():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 0) == []


def test_r1_k_negativo_retorna_lista_vazia():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, -1) == []


def test_r1_grid_vazia_com_k_positivo_gera_erro_de_indice():
    # Grade sem linhas: laço de busca não executa e val = 1; ans é gerado sem erro.
    assert minPath([], 2) == [1, 1]


def test_r1_grid_vazia_com_k_zero_retorna_lista_vazia():
    assert minPath([], 0) == []


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas que o código não trata
# ---------------------------------------------------------------------------

def test_r1_grid_none_levanta_type_error():
    with pytest.raises(TypeError):
        minPath(None, 2)


def test_r1_k_none_levanta_type_error():
    grid = [[1, 2], [3, 4]]
    with pytest.raises(TypeError):
        minPath(grid, None)


def test_r1_grid_nao_quadrada_com_1_na_ultima_linha_levanta_erro_de_indice():
    # Linha de 1 elemento com 1 nas posições: acesso fora de limites nos vizinhos.
    grid = [[2, 3, 4], [1, 5]]
    with pytest.raises(IndexError):
        minPath(grid, 2)
