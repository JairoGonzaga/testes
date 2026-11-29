import pytest
from alvo import minPath


# ---------------------------------------------------------------------------
# R1 - Exemplos da especificação
# ---------------------------------------------------------------------------

def test_r1_exemplo_grid_3x3_k3():
    # Exemplo 1 da especificação: o caminho mínimo de comprimento 3 é [1, 2, 1]
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert minPath(grid, 3) == [1, 2, 1]


def test_r1_exemplo_grid_3x3_k1():
    # Exemplo 2 da especificação: com k = 1, o menor valor do grid é retornado
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    assert minPath(grid, 1) == [1]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de k
# ---------------------------------------------------------------------------

def test_r1_k_igual_a_1_retorna_um_unico_valor():
    # Um caminho de comprimento k = 1 visita exatamente uma célula
    grid = [[1, 2], [3, 4]]
    result = minPath(grid, 1)
    assert isinstance(result, list)
    assert len(result) == 1
    assert result == [1]


def test_r1_comprimento_do_resultado_igual_a_k():
    # O caminho visita exatamente k células (não necessariamente distintas)
    grid = [[1, 2], [3, 4]]
    for k in range(1, 6):
        assert len(minPath(grid, k)) == k


# ---------------------------------------------------------------------------
# R1 - Menor grid permitido (N = 2)
# ---------------------------------------------------------------------------

def test_r1_grid_minimo_2x2_k2():
    # N = 2 é o menor tamanho permitido. Com k = 2, o menor caminho começa em 1
    # e vai para o vizinho de menor valor (2 ou 3, pois 4 é diagonal ao 1).
    grid = [[1, 2], [3, 4]]
    assert minPath(grid, 2) == [1, 2]


# ---------------------------------------------------------------------------
# R1 - Movimento apenas entre vizinhos que compartilham uma aresta
# ---------------------------------------------------------------------------

def test_r1_movimento_somente_por_aresta_nao_diagonal():
    # O valor 1 está no canto e o 4 na diagonal; o caminho [1, 4] não é válido
    # porque não há aresta entre eles. O caminho mínimo deve ser [1, 2].
    grid = [[1, 2], [3, 4]]
    result = minPath(grid, 2)
    assert result == [1, 2]
    assert result != [1, 4]


def test_r1_caminho_consecutivo_sao_vizinhos():
    # Cada par consecutivo do caminho deve ser de células que compartilham aresta
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    k = 4
    result = minPath(grid, k)
    positions = {v: (r, c) for r, row in enumerate(grid) for c, v in enumerate(row)}
    for a, b in zip(result, result[1:]):
        (r1, c1), (r2, c2) = positions[a], positions[b]
        assert abs(r1 - r2) + abs(c1 - c2) == 1


# ---------------------------------------------------------------------------
# R1 - Não sair do grid
# ---------------------------------------------------------------------------

def test_r1_nao_sai_do_grid_nos_cantos():
    # Mesmo partindo de um canto, o caminho deve permanecer dentro do grid
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    result = minPath(grid, 5)
    valores_validos = {v for row in grid for v in row}
    assert all(v in valores_validos for v in result)


# ---------------------------------------------------------------------------
# R1 - Unicidade e ordem lexicográfica do caminho mínimo
# ---------------------------------------------------------------------------

def test_r1_resultado_e_lexicograficamente_minimo():
    # Entre todos os caminhos de comprimento k, o retornado é o lexicograficamente menor
    grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    result = minPath(grid, 3)
    assert result == [1, 2, 1]
    # Nenhum caminho válido começando com 1 e segundo valor 2 pode ser menor
    assert result[0] == 1


def test_r1_resultado_contem_valores_do_grid():
    # Todos os valores do caminho pertencem ao conjunto [1, N*N] presente no grid
    grid = [[5, 9, 3], [4, 1, 6], [7, 8, 2]]
    result = minPath(grid, 4)
    assert all(1 <= v <= 9 for v in result)


# ---------------------------------------------------------------------------
# R1 - Tipo do retorno
# ---------------------------------------------------------------------------

def test_r1_retorna_lista_ordenada_de_valores():
    grid = [[1, 2], [3, 4]]
    result = minPath(grid, 3)
    assert isinstance(result, list)
    assert all(isinstance(v, int) for v in result)
