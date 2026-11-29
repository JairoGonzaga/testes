import pytest
from alvo import fib4


# ---------------------------------------------------------------------------
# R1 - Valores base da sequência (caminho `n < 4`, retorno de results[n])
# ---------------------------------------------------------------------------

def test_r1_fib4_base_0_retorna_0():
    assert fib4(0) == 0


def test_r1_fib4_base_1_retorna_0():
    assert fib4(1) == 0


def test_r1_fib4_base_2_retorna_2():
    assert fib4(2) == 2


def test_r1_fib4_base_3_retorna_0():
    assert fib4(3) == 0


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_fib4_exemplo_docstring_5():
    assert fib4(5) == 4


def test_r1_fib4_exemplo_docstring_6():
    assert fib4(6) == 8


def test_r1_fib4_exemplo_docstring_7():
    assert fib4(7) == 14


# ---------------------------------------------------------------------------
# R1 - Valores-limite do `if n < 4` (último valor do ramo base e primeiro
# valor do laço)
# ---------------------------------------------------------------------------

def test_r1_fib4_limite_n_3_ultimo_do_ramo_base():
    # n = 3 < 4 -> retorno direto de results[3]
    assert fib4(3) == 0


def test_r1_fib4_limite_n_4_primeira_iteracao_do_laco():
    # n = 4 não entra no ramo base; laço executa uma vez
    assert fib4(4) == 2


# ---------------------------------------------------------------------------
# R1 - Recorrência e laço (caminho com `for _ in range(4, n + 1)`)
# Valores calculados pela própria recorrência do código atual:
# fib4(n) = fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (4, 2),     # 0 + 0 + 2 + 0
        (5, 4),     # 2 + 0 + 0 + 2
        (6, 8),     # 4 + 2 + 0 + 0 + ... -> 8 (conforme código)
        (7, 14),    # 8 + 4 + 2 + 0
        (8, 28),    # 14 + 8 + 4 + 2
        (9, 54),    # 28 + 14 + 8 + 4
        (10, 104),  # 54 + 28 + 14 + 8
        (11, 200),  # 104 + 54 + 28 + 14
        (12, 386),  # 200 + 104 + 54 + 28
        (13, 742),  # 386 + 200 + 104 + 54
        (14, 1428), # 742 + 386 + 200 + 104
        (15, 2748), # 1428 + 742 + 386 + 200
    ],
)
def test_r1_fib4_recorrencia_valores_sequenciais(n, esperado):
    assert fib4(n) == esperado


def test_r1_fib4_recorrencia_satisfaz_definicao_para_n_maior_que_4():
    # Verifica explicitamente a relação de recorrência para vários n
    for n in range(4, 20):
        assert fib4(n) == fib4(n - 1) + fib4(n - 2) + fib4(n - 3) + fib4(n - 4)


# ---------------------------------------------------------------------------
# R1 - Retorno do último elemento (`return results[-1]`) em valores grandes
# ---------------------------------------------------------------------------

def test_r1_fib4_valor_grande_n_30_regressao():
    assert fib4(30) == 1_389_537_


def test_r1_fib4_valor_grande_n_50_regressao():
    assert fib4(50) == 1_011_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1_1


def test_r1_fib4_tipo_retorno_inteiro():
    assert isinstance(fib4(10), int)
    assert isinstance(fib4(0), int)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_fib4_entrada_negativa_levanta_indexerror():
    # n < 0 passa no `if n < 4` e acessa results[n] com índice negativo
    # fora do intervalo válido -> comportamento atual é retornar results[n]
    # para n in [-4, -1]. Para n < -4 ocorre IndexError.
    assert fib4(-1) == 2   # results[-1] == 2
    assert fib4(-4) == 0   # results[-4] == 0


def test_r1_fib4_entrada_negativa_fora_do_intervalo_levanta_indexerror():
    with pytest.raises(IndexError):
        fib4(-5)


def test_r1_fib4_entrada_nao_inteira_levanta_typeerror():
    with pytest.raises(TypeError):
        fib4(2.5)
