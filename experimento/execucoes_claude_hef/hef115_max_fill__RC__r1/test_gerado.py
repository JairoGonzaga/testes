import math
import pytest
from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2_docstring():
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_docstring_grade_vazia():
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# ---------------------------------------------------------------------------
# R1 - Caminhos do laço e da soma (cada linha do grid é um poço independente)
# ---------------------------------------------------------------------------

def test_r1_linha_unica_com_agua_exata_na_capacidade():
    # sum=4, capacity=4 -> ceil(1.0) = 1
    assert max_fill([[1, 1, 1, 1]], 4) == 1


def test_r1_linha_unica_sem_agua():
    assert max_fill([[0, 0, 0, 0]], 3) == 0


def test_r1_linha_unica_um_unico_litro():
    assert max_fill([[1]], 1) == 1


def test_r1_linha_unica_um_unico_zero():
    assert max_fill([[0]], 1) == 0


def test_r1_uma_linha_com_mais_agua_que_capacidade_arredonda_para_cima():
    # sum=5, capacity=2 -> ceil(2.5) = 3
    assert max_fill([[1, 1, 1, 1, 1]], 2) == 3


def test_r1_soma_uma_unidade_acima_de_multiplo_da_capacidade():
    # sum=3, capacity=2 -> ceil(1.5) = 2
    assert max_fill([[1, 1, 1]], 2) == 2


def test_r1_soma_igual_a_multiplo_da_capacidade_nao_arredonda():
    # sum=4, capacity=2 -> ceil(2.0) = 2
    assert max_fill([[1, 1, 1, 1]], 2) == 2


def test_r1_soma_uma_unidade_abaixo_de_multiplo_da_capacidade():
    # sum=3, capacity=4 -> ceil(0.75) = 1
    assert max_fill([[1, 1, 1, 0]], 4) == 1


def test_r1_soma_menor_que_capacidade_gera_um_balde():
    # sum=1, capacity=10 -> ceil(0.1) = 1
    assert max_fill([[0, 1, 0, 0]], 10) == 1


def test_r1_soma_zero_com_capacidade_maxima():
    assert max_fill([[0, 0, 0]], 10) == 0


def test_r1_soma_exatamente_igual_a_capacidade_maxima():
    # sum=10, capacity=10 -> 1
    assert max_fill([[1] * 10], 10) == 1


def test_r1_soma_um_acima_da_capacidade_maxima():
    # sum=11, capacity=10 -> 2
    assert max_fill([[1] * 11], 10) == 2


def test_r1_linhas_sao_somadas_independentemente():
    # linha1 sum=3 cap=2 -> 2 ; linha2 sum=2 cap=2 -> 1 ; total 3
    grid = [[1, 1, 1], [1, 1, 0]]
    assert max_fill(grid, 2) == 3


def test_r1_linhas_com_resto_nao_se_somam_antes_do_ceil():
    # Cada linha arredonda separadamente: 1+1+1 = 3 (e não ceil(3/2)=2)
    grid = [[1], [1], [1]]
    assert max_fill(grid, 2) == 3


def test_r1_muitas_linhas_com_zeros_e_um_poco_cheio():
    grid = [[0, 0], [0, 0], [1, 0], [0, 0]]
    assert max_fill(grid, 1) == 1


def test_r1_todas_as_linhas_zeradas_com_varias_linhas():
    grid = [[0, 0, 0] for _ in range(5)]
    assert max_fill(grid, 3) == 0


def test_r1_todas_as_linhas_cheias_mesma_capacidade():
    grid = [[1, 1, 1, 1] for _ in range(3)]
    # cada linha: ceil(4/4)=1 -> total 3
    assert max_fill(grid, 4) == 3


def test_r1_mistura_de_linhas_vazias_e_cheias():
    grid = [[0, 0, 0, 0], [1, 1, 1, 1], [0, 0, 0, 0], [1, 0, 0, 0]]
    # 0 + ceil(4/3)=2 + 0 + ceil(1/3)=1 -> 3
    assert max_fill(grid, 3) == 3


def test_r1_grade_de_uma_coluna_so():
    grid = [[1], [0], [1], [1]]
    assert max_fill(grid, 1) == 3


def test_r1_grade_de_uma_linha_so_com_capacidade_um():
    assert max_fill([[1, 0, 1, 1, 0, 1]], 1) == 4


# ---------------------------------------------------------------------------
# R1 - Valores-limite de tamanho da grade (1 e 10^2)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_grade_1x1_com_agua():
    assert max_fill([[1]], 10) == 1


def test_r1_limite_inferior_grade_1x1_sem_agua():
    assert max_fill([[0]], 10) == 0


def test_r1_limite_superior_100_linhas_todas_com_um_litro():
    grid = [[1] for _ in range(100)]
    assert max_fill(grid, 1) == 100


def test_r1_limite_superior_100_linhas_todas_zeradas():
    grid = [[0] for _ in range(100)]
    assert max_fill(grid, 1) == 0


def test_r1_limite_superior_100_colunas_uma_linha():
    grid = [[1] * 100]
    # sum=100, cap=1 -> 100
    assert max_fill(grid, 1) == 100


def test_r1_limite_superior_100x100_cheia_capacidade_maxima():
    grid = [[1] * 100 for _ in range(100)]
    # cada linha sum=100, cap=10 -> 10 ; 100 linhas -> 1000
    assert max_fill(grid, 10) == 1000


def test_r1_limite_superior_100x100_zerada():
    grid = [[0] * 100 for _ in range(100)]
    assert max_fill(grid, 10) == 0


def test_r1_100x100_padrao_misto_cap_3():
    grid = [[(i + j) % 2 for j in range(100)] for i in range(100)]
    esperado = sum(math.ceil(sum(linha) / 3) for linha in grid)
    assert max_fill(grid, 3) == esperado


# ---------------------------------------------------------------------------
# R1 - Valores-limite de capacidade (1 e 10)
# ---------------------------------------------------------------------------

def test_r1_capacidade_minima_1_soma_grande():
    assert max_fill([[1, 1, 1, 1, 1, 1, 1]], 1) == 7


def test_r1_capacidade_minima_1_zerado():
    assert max_fill([[0, 0, 0]], 1) == 0


def test_r1_capacidade_maxima_10_soma_pequena():
    assert max_fill([[1, 1, 0, 0]], 10) == 1


def test_r1_capacidade_maxima_10_zerado():
    assert max_fill([[0, 0, 0]], 10) == 0


def test_r1_capacidade_logo_abaixo_do_maximo_9():
    # sum=10, cap=9 -> ceil(1.11)=2
    assert max_fill([[1] * 10], 9) == 2


def test_r1_capacidade_logo_acima_do_minimo_2():
    # sum=5, cap=2 -> ceil(2.5)=3
    assert max_fill([[1] * 5], 2) == 3


# ---------------------------------------------------------------------------
# R1 - Tipos de retorno e entradas em formatos alternativos
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro():
    resultado = max_fill([[1, 0, 1]], 2)
    assert isinstance(resultado, int)


def test_r1_retorno_para_grade_vazia_de_linhas_e_zero():
    assert max_fill([], 3) == 0


def test_r1_aceita_tuplas_como_linhas():
    grid = ((1, 1, 1), (0, 1, 0))
    # sum=3 cap=2 -> 2 ; sum=1 cap=2 -> 1 ; total 3
    assert max_fill(grid, 2) == 3


def test_r1_aceita_valores_booleanos_como_zero_um():
    grid = [[True, False, True], [False, False, False]]
    # sum=2 cap=2 -> 1 ; sum=0 -> 0
    assert max_fill(grid, 2) == 1


# ---------------------------------------------------------------------------
# R1 - Entradas fora das restrições (comportamento atual observado)
# ---------------------------------------------------------------------------

def test_r1_capacidade_zero_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        max_fill([[1, 1]], 0)


def test_r1_capacidade_zero_com_linha_vazia_levanta_zero_division_error():
    # sum(arr)/capacity é avaliado mesmo com soma zero
    with pytest.raises(ZeroDivisionError):
        max_fill([[0, 0]], 0)


def test_r1_capacidade_negativa_com_agua_produz_numero_negativo():
    # ceil(2/-1) = -2
    assert max_fill([[1, 1]], -1) == -2


def test_r1_capacidade_negativa_sem_agua_produz_zero_negativo():
    # ceil(0/-3) = -0 -> 0
    assert max_fill([[0, 0]], -3) == 0


def test_r1_capacidade_float_usa_divisao_real():
    # sum=3, cap=2.0 -> ceil(1.5)=2
    assert max_fill([[1, 1, 1]], 2.0) == 2


def test_r1_capacidade_float_fracionaria():
    # sum=2, cap=0.5 -> ceil(4.0)=4
    assert max_fill([[1, 1]], 0.5) == 4


# ---- testes adicionais (rodada 1) ----
import math
from alvo import max_fill


# ---- testes adicionais (rodada 2) ----
import ast
import inspect
from alvo import max_fill


def _literal_apos_assinatura():
    fonte = inspect.getsource(max_fill)
    arvore = ast.parse(fonte)
    funcao = arvore.body[0]
    for no in funcao.body:
        if isinstance(no, ast.Expr) and isinstance(no.value, ast.Constant) and isinstance(no.value.value, str):
            return no.value.value
    raise AssertionError("bloco de string da especificação não encontrado")


def test_r1_literal_especificacao_nao_inicia_com_marcador_xx():
    assert not _literal_apos_assinatura().startswith("XX")


def test_r1_literal_especificacao_nao_termina_com_marcador_xx():
    assert not _literal_apos_assinatura().endswith("XX")


def test_r1_literal_especificacao_nao_contem_marcador_xx():
    assert "XX" not in _literal_apos_assinatura()


def test_r1_literal_especificacao_inicia_com_frase_da_especificacao():
    assert _literal_apos_assinatura().lstrip().startswith(
        "You are given a rectangular grid of wells."
    )


def test_r1_literal_especificacao_termina_com_restricao_de_capacidade():
    assert _literal_apos_assinatura().rstrip().endswith("* 1 <= capacity <= 10")


def test_r1_literal_especificacao_mantem_saida_exemplo_1():
    assert "Output: 6" in _literal_apos_assinatura()


def test_r1_literal_especificacao_mantem_saida_exemplo_2():
    assert "Output: 5" in _literal_apos_assinatura()


def test_r1_literal_especificacao_mantem_saida_exemplo_3():
    assert "Output: 0" in _literal_apos_assinatura()
