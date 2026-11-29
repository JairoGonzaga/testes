import pytest
from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2_docstring():
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_docstring_sem_agua():
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# ---------------------------------------------------------------------------
# R1 - Caminhos de cálculo: math.ceil(sum(linha) / capacity) por linha
# ---------------------------------------------------------------------------

def test_r1_linha_unica_com_agua_menor_que_capacidade():
    # ceil(1/10) = 1
    assert max_fill([[0, 0, 0, 1]], 10) == 1


def test_r1_linha_unica_com_agua_igual_a_capacidade():
    # ceil(3/3) = 1 (limite exato, sem arredondamento)
    assert max_fill([[1, 1, 1]], 3) == 1


def test_r1_linha_unica_com_agua_um_acima_da_capacidade():
    # ceil(4/3) = 2 (um acima do limite força novo rebaixamento)
    assert max_fill([[1, 1, 1, 1]], 3) == 2


def test_r1_linha_unica_com_agua_um_abaixo_de_multiplo_da_capacidade():
    # ceil(5/3) = 2
    assert max_fill([[1, 1, 1, 1, 1]], 3) == 2


def test_r1_linha_com_agua_multiplo_exato_da_capacidade():
    # ceil(6/3) = 2 (múltiplo exato, sem arredondamento extra)
    assert max_fill([[1, 1, 1, 1, 1, 1]], 3) == 2


def test_r1_linha_toda_cheia_capacidade_1():
    # ceil(4/1) = 4
    assert max_fill([[1, 1, 1, 1]], 1) == 4


def test_r1_linha_toda_cheia_capacidade_maxima():
    # ceil(10/10) = 1
    assert max_fill([[1] * 10], 10) == 1


def test_r1_linha_toda_cheia_capacidade_maxima_mais_um():
    # ceil(11/10) = 2
    assert max_fill([[1] * 11], 10) == 2


def test_r1_soma_de_varias_linhas_independentes():
    # linhas: ceil(2/2)=1, ceil(3/2)=2, ceil(0/2)=0 -> total 3
    grid = [[1, 1, 0], [1, 1, 1], [0, 0, 0]]
    assert max_fill(grid, 2) == 3


def test_r1_linhas_com_agua_isolada_cada_uma_conta_um_rebaixamento():
    # cada linha ceil(1/5)=1 -> total 3
    grid = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    assert max_fill(grid, 5) == 3


def test_r1_linha_vazia_contribui_zero():
    # ceil(0/c) = 0 para qualquer linha sem água
    assert max_fill([[0, 0, 0, 0]], 4) == 0


def test_r1_mistura_linhas_vazias_e_cheias():
    # ceil(0/2)=0, ceil(4/2)=2, ceil(0/2)=0 -> total 2
    grid = [[0, 0, 0, 0], [1, 1, 1, 1], [0, 0, 0, 0]]
    assert max_fill(grid, 2) == 2


# ---------------------------------------------------------------------------
# R1 - Formato da grade e tamanhos (limites de dimensão)
# ---------------------------------------------------------------------------

def test_r1_grade_com_uma_unica_celula_com_agua():
    assert max_fill([[1]], 1) == 1


def test_r1_grade_com_uma_unica_celula_sem_agua():
    assert max_fill([[0]], 1) == 0


def test_r1_grade_uma_linha_muitas_colunas():
    grid = [[1, 0, 1, 0, 1, 0, 1, 0, 1, 0]]
    # ceil(5/2) = 3
    assert max_fill(grid, 2) == 3


def test_r1_grade_muitas_linhas_uma_coluna():
    grid = [[1], [0], [1], [1]]
    # ceil(1/3)=1, ceil(0/3)=0, ceil(1/3)=1, ceil(1/3)=1 -> 3
    assert max_fill(grid, 3) == 3


def test_r1_grade_quadrada_pequena():
    grid = [[1, 1], [1, 1]]
    # ceil(2/1)=2 por linha -> 4
    assert max_fill(grid, 1) == 4


def test_r1_grade_com_100_linhas_limite_superior():
    # limite de constraints: grid.length <= 10^2
    grid = [[1] for _ in range(100)]
    # ceil(1/1)=1 por linha -> 100
    assert max_fill(grid, 1) == 100


def test_r1_grade_com_100_colunas_limite_superior():
    grid = [[1] * 100]
    # ceil(100/10) = 10
    assert max_fill(grid, 10) == 10


# ---------------------------------------------------------------------------
# R1 - Limites da capacidade (1 <= capacity <= 10)
# ---------------------------------------------------------------------------

def test_r1_capacidade_minima_1():
    grid = [[1, 0, 1], [1, 1, 0]]
    # ceil(2/1)=2 + ceil(2/1)=2 -> 4
    assert max_fill(grid, 1) == 4


def test_r1_capacidade_maxima_10():
    grid = [[1] * 10, [1] * 9, [0] * 10]
    # ceil(10/10)=1 + ceil(9/10)=1 + ceil(0/10)=0 -> 2
    assert max_fill(grid, 10) == 2


def test_r1_capacidade_fora_do_limite_superior_11_nao_e_validada():
    # Comportamento atual: capacidade > 10 não gera erro, apenas calcula
    grid = [[1] * 11]
    # ceil(11/11)=1
    assert max_fill(grid, 11) == 1


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / bordas do código atual
# ---------------------------------------------------------------------------

def test_r1_capacidade_zero_levanta_zero_division_error():
    # Comportamento atual: divisão por zero propaga ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        max_fill([[1, 1]], 0)


def test_r1_grade_vazia_retorna_zero():
    # Comportamento atual: sum([]) == 0 (lista externa vazia)
    assert max_fill([], 3) == 0


def test_r1_linha_vazia_dentro_da_grade_retorna_zero_para_ela():
    # Comportamento atual: sum([]) == 0 -> ceil(0/c) = 0
    assert max_fill([[]], 3) == 0


def test_r1_grade_com_linhas_vazias_e_preenchidas():
    grid = [[], [1, 1, 1]]
    # ceil(0/2)=0 + ceil(3/2)=2 -> 2
    assert max_fill(grid, 2) == 2


def test_r1_valores_nao_binarios_sao_somados_como_numeros():
    # Comportamento atual: não valida 0|1, soma os valores diretamente
    grid = [[2, 3]]
    # ceil(5/2)=3
    assert max_fill(grid, 2) == 3


def test_r1_retorno_e_inteiro_para_entrada_valida():
    result = max_fill([[1, 0, 1]], 2)
    assert isinstance(result, int)
    assert result == 1


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import max_fill


# ---- testes adicionais (rodada 2) ----
import inspect
from alvo import max_fill

_SOURCE = inspect.getsource(max_fill)

_SPEC_DOCSTRING = (
    '\n    You are given a rectangular grid of wells. Each row represents a single well,\n'
    '    and each 1 in a row represents a single unit of water.\n'
    '    Each well has a corresponding bucket that can be used to extract water from it, \n'
    '    and all buckets have the same capacity.\n'
    '    Your task is to use the buckets to empty the wells.\n'
    '    Output the number of times you need to lower the buckets.\n'
    '\n'
    '    Example 1:\n'
    '        Input: \n'
    '            grid : [[0,0,1,0], [0,1,0,0], [1,1,1,1]]\n'
    '            bucket_capacity : 1\n'
    '        Output: 6\n'
    '\n'
    '    Example 2:\n'
    '        Input: \n'
    '            grid : [[0,0,1,1], [0,0,0,0], [1,1,1,1], [0,1,1,1]]\n'
    '            bucket_capacity : 2\n'
    '        Output: 5\n'
    '    \n'
    '    Example 3:\n'
    '        Input: \n'
    '            grid : [[0,0,0], [0,0,0]]\n'
    '            bucket_capacity : 5\n'
    '        Output: 0\n'
    '\n'
    '    Constraints:\n'
    '        * all wells have the same length\n'
    '        * 1 <= grid.length <= 10^2\n'
    '        * 1 <= grid[:,1].length <= 10^2\n'
    '        * grid[i][j] -> 0 | 1\n'
    '        * 1 <= capacity <= 10\n'
    '    '
)


def test_r1_codigo_fonte_contem_docstring_especificada_literal():
    # Fixa a docstring inteira (incluindo espaços) no código-fonte
    assert _SPEC_DOCSTRING in _SOURCE


def test_r1_docstring_nao_tem_texto_espurio_antes_do_fechamento_da_aspa():
    # Garante que o bloco de docstring começa exatamente com """ + especificação
    assert '"""\n    You are given a rectangular grid of wells.' in _SOURCE


def test_r1_docstring_nao_tem_texto_espurio_depois_do_conteudo():
    # Garante que nada é inserido entre o último "capacity <= 10" e o fechamento
    assert '* 1 <= capacity <= 10\n    """' in _SOURCE


def test_r1_codigo_fonte_nao_contem_marcador_xx_na_docstring():
    assert "XX" not in _SOURCE
