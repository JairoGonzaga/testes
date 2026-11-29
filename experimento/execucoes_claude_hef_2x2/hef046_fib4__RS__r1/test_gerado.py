import pytest

from alvo import fib4


# ---------------------------------------------------------------------------
# R1 — Casos base (n < 4): valores fixos da sequência
# ---------------------------------------------------------------------------

def test_r1_caso_base_n0_retorna_0():
    assert fib4(0) == 0


def test_r1_caso_base_n1_retorna_0():
    assert fib4(1) == 0


def test_r1_caso_base_n2_retorna_2():
    assert fib4(2) == 2


def test_r1_caso_base_n3_retorna_0():
    assert fib4(3) == 0


# ---------------------------------------------------------------------------
# R1 — Valores exemplificados na docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_fib4_5_retorna_4():
    assert fib4(5) == 4


def test_r1_exemplo_docstring_fib4_6_retorna_8():
    assert fib4(6) == 8


def test_r1_exemplo_docstring_fib4_7_retorna_14():
    assert fib4(7) == 14


# ---------------------------------------------------------------------------
# R1 — Valores-limite do if n < 4 (fronteira entre caso base e laço)
# ---------------------------------------------------------------------------

def test_r1_limite_n3_usa_caso_base_e_nao_laco():
    # n = 3 é o último valor coberto por results[n] (n < 4 é verdadeiro)
    assert fib4(3) == 0


def test_r1_limite_n4_entra_no_laco_pela_primeira_vez():
    # n = 4 é o primeiro valor que executa o laço (n < 4 é falso)
    # fib4(4) = 0 + 0 + 2 + 0 = 2
    assert fib4(4) == 2


# ---------------------------------------------------------------------------
# R1 — Recorrência para valores maiores (caminho do laço)
# ---------------------------------------------------------------------------

def test_r1_recorrencia_n8():
    # 4 + 8 + 14 + 0... conforme cálculo do código atual: fib4(8) = 28
    assert fib4(8) == 28


def test_r1_recorrencia_n9():
    assert fib4(9) == 54


def test_r1_recorrencia_n10():
    assert fib4(10) == 104


def test_r1_recorrencia_n11():
    assert fib4(11) == 200


def test_r1_recorrencia_n12():
    assert fib4(12) == 386


def test_r1_recorrencia_n20():
    assert fib4(20) == 7760


def test_r1_recorrencia_n30():
    assert fib4(30) == 1292232


# ---------------------------------------------------------------------------
# R1 — Laço: verificação de consistência da recorrência
# fib4(n) == fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4) para n >= 4
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", list(range(4, 25)))
def test_r1_recorrencia_consistente_com_definicao(n):
    esperado = fib4(n - 1) + fib4(n - 2) + fib4(n - 3) + fib4(n - 4)
    assert fib4(n) == esperado


# ---------------------------------------------------------------------------
# R1 — Tipo de retorno (inteiro para entradas válidas)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 5, 10, 20])
def test_r1_retorno_e_inteiro(n):
    assert isinstance(fib4(n), int)


# ---------------------------------------------------------------------------
# Entradas inválidas — comportamento atual do código
# n < 0: results[n] com índice negativo acessa a lista por trás,
#        portanto não levanta exceção para n in {-1,-2,-3,-4}
#        e levanta IndexError para n <= -5.
# ---------------------------------------------------------------------------

def test_entrada_invalida_negativo_menos1_indexa_do_fim():
    # results[-1] == 2
    assert fib4(-1) == 2


def test_entrada_invalida_negativo_menos2_indexa_do_fim():
    # results[-2] == 0
    assert fib4(-2) == 0


def test_entrada_invalida_negativo_menos3_indexa_do_fim():
    # results[-3] == 0
    assert fib4(-3) == 0


def test_entrada_invalida_negativo_menos4_indexa_do_fim():
    # results[-4] == 0
    assert fib4(-4) == 0


def test_entrada_invalida_negativo_menos5_levanta_indexerror():
    with pytest.raises(IndexError):
        fib4(-5)


def test_entrada_invalida_negativo_grande_levanta_indexerror():
    with pytest.raises(IndexError):
        fib4(-100)
