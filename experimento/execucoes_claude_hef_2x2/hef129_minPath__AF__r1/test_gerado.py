import pytest
from alvo import minPath


# ---------------------------------------------------------------------------
# R1 — Comportamento principal descrito na docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_grid_3x3_k3():
    # Exemplo fornecido na especificação
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_exemplo_2_grid_3x3_k1():
    # Exemplo fornecido na especificação
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 1) == [1]


def test_r1_retorna_lista_com_exatamente_k_valores():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    for k in range(1, 6):
        resultado = minPath(grid, k)
        assert isinstance(resultado, list)
        assert len(resultado) == k


def test_r1_valores_pertencem_ao_grid():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    valores = {v for linha in grid for v in linha}
    resultado = minPath(grid, 4)
    assert all(v in valores for v in resultado)


def test_r1_caminho_percorre_celulas_vizinhas_por_aresta():
    # Cada passo deve ir para uma célula que compartilha uma aresta com a anterior.
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    posicoes = {v: (i, j) for i, linha in enumerate(grid) for j, v in enumerate(linha)}
    resultado = minPath(grid, 5)
    for a, b in zip(resultado, resultado[1:]):
        (ia, ja), (ib, jb) = posicoes[a], posicoes[b]
        assert abs(ia - ib) + abs(ja - jb) == 1


def test_r1_caminho_minimo_lexicografico_k2():
    # Menor caminho de tamanho 2 é começar em 1 e ir ao vizinho de menor valor (2).
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 2) == [1, 2]


# ---------------------------------------------------------------------------
# R1 — Valores-limite (fronteiras)
# ---------------------------------------------------------------------------

def test_r1_limite_grid_minimo_2x2_k1():
    grid = [[2, 3], [1, 4]]
    assert minPath(grid, 1) == [1]


def test_r1_limite_k_igual_a_1_retorna_menor_valor_do_grid():
    grid = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
    assert minPath(grid, 1) == [1]


def test_r1_limite_grid_2x2_k_maior_que_n_quadrado():
    # k pode ser maior que N*N, pois celulas podem ser revisitadas
    grid = [[1, 2], [3, 4]]
    resultado = minPath(grid, 10)
    assert len(resultado) == 10


def test_r1_caminho_pode_revisitar_celulas():
    # Como "not necessarily distinct", o caminho mínimo para k=3 em 2x2
    # deve poder repetir a célula de valor 1: [1, 2, 1].
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_resultado_unico_mesmo_grid_chamadas_repetidas():
    # "It is guaranteed that the answer is unique": chamadas repetidas devem coincidir.
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 3) == minPath(grid, 3)
