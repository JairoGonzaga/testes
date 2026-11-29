import pytest
from alvo import minPath


# ---------------------------------------------------------------------------
# R1 — Exemplos oficiais da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_grid_3x3_k3():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_exemplo_2_grid_3x3_k1():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 1) == [1]


# ---------------------------------------------------------------------------
# R1 — Tamanho do resultado: deve conter exatamente k valores
# ---------------------------------------------------------------------------

def test_r1_resultado_tem_exatamente_k_elementos():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    for k in range(1, 8):
        assert len(minPath(grid, k)) == k


# ---------------------------------------------------------------------------
# R1 — Valores do resultado pertencem ao grid
# ---------------------------------------------------------------------------

def test_r1_valores_do_resultado_pertencem_ao_grid():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    valores = {v for linha in grid for v in linha}
    resultado = minPath(grid, 4)
    assert all(v in valores for v in resultado)


# ---------------------------------------------------------------------------
# R1 — Caminho de tamanho 1 é o menor valor do grid (fronteira de k)
# ---------------------------------------------------------------------------

def test_r1_k1_retorna_menor_valor_do_grid():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 1) == [min(v for l in grid for v in l)]


# ---------------------------------------------------------------------------
# R1 — Caminho deve respeitar adjacência por aresta (movimento entre vizinhos)
# ---------------------------------------------------------------------------

def test_r1_passos_sao_entre_celulas_vizinhas():
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    resultado = minPath(grid, 5)
    posicoes = {v: (i, j) for i, linha in enumerate(grid) for j, v in enumerate(linha)}
    for a, b in zip(resultado, resultado[1:]):
        (i1, j1), (i2, j2) = posicoes[a], posicoes[b]
        assert abs(i1 - i2) + abs(j1 - j2) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho mínimo lexicográfico: o primeiro valor é o menor possível
# ---------------------------------------------------------------------------

def test_r1_resultado_e_lexicograficamente_minimo_no_primeiro_passo():
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    resultado = minPath(grid, 3)
    assert resultado[0] == 1


# ---------------------------------------------------------------------------
# R1 — Grid mínimo permitido (N = 2)
# ---------------------------------------------------------------------------

def test_r1_grid_minimo_2x2():
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 1) == [1]
    assert minPath(grid, 2) == [1, 2]
