import pytest

from alvo import fib4


# ---------------------------------------------------------------------------
# R1 - Casos base (n < 4): caminho do "return results[n]"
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
# R1 - Valores-limite da comparação "n < 4"
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n3_e_ultimo_caso_base():
    # n = 3 é o último valor que cai no ramo "n < 4"
    assert fib4(3) == 0


def test_r1_limite_superior_n4_entra_no_laco():
    # n = 4 é o primeiro valor que sai do ramo "n < 4" e entra no laço
    assert fib4(4) == 2


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (>>>)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_fib4_5_igual_4():
    assert fib4(5) == 4


def test_r1_exemplo_docstring_fib4_6_igual_8():
    assert fib4(6) == 8


def test_r1_exemplo_docstring_fib4_7_igual_14():
    assert fib4(7) == 14


# ---------------------------------------------------------------------------
# R1 - Recorrência fib4(n) = fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4)
# Valores calculados pelo código atual, fixados como regressão.
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (4, 2),
        (5, 4),
        (6, 8),
        (7, 14),
        (8, 26),
        (9, 48),
        (10, 88),
        (11, 162),
        (12, 298),
        (13, 548),
        (14, 1008),
        (15, 1854),
        (16, 3410),
        (17, 6272),
        (18, 11536),
        (19, 21218),
        (20, 39026),
    ],
)
def test_r1_recorrencia_valores_fixos(n, esperado):
    assert fib4(n) == esperado


def test_r1_recorrencia_respeita_soma_dos_quatro_anteriores():
    # Verifica explicitamente a relação de recorrência para vários n
    valores = {k: fib4(k) for k in range(0, 25)}
    for n in range(4, 25):
        assert valores[n] == (
            valores[n - 1] + valores[n - 2] + valores[n - 3] + valores[n - 4]
        ), f"recorrência violada em n={n}"


# ---------------------------------------------------------------------------
# R1 - Entradas grandes (exercitam o laço por muitas iterações)
# ---------------------------------------------------------------------------

def test_r1_entrada_grande_n50():
    assert fib4(50) == 1094519322788


def test_r1_entrada_grande_n100():
    assert fib4(100) == 2025466796575893210254


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / fora do domínio
# O código atual usa indexação de lista: n negativo não entra nos ramos
# e pode resultar em IndexError (n<0 -> results[n] com n negativo ainda
# indexa, mas n <= -5 excede a lista). Fixa-se o comportamento atual.
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_negativa_menos1_retorna_ultimo_elemento_da_lista():
    # results[-1] == 0
    assert fib4(-1) == 0


def test_r1_entrada_invalida_negativa_menos2_retorna_penultimo_elemento_da_lista():
    # results[-2] == 0
    assert fib4(-2) == 0


def test_r1_entrada_invalida_negativa_menos3_retorna_antepenultimo_elemento_da_lista():
    # results[-3] == 0
    assert fib4(-3) == 0


def test_r1_entrada_invalida_negativa_menos4_retorna_primeiro_elemento_da_lista():
    # results[-4] == 0
    assert fib4(-4) == 0


def test_r1_entrada_invalida_negativa_fora_da_lista_levanta_index_error():
    # results tem 4 elementos; índice -5 está fora do intervalo
    with pytest.raises(IndexError):
        fib4(-5)
