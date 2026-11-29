import pytest

from alvo import fibfib


# R1 — Casos base e caminhos explícitos do código
# Caminho: if n == 0 -> return 0
def test_r1_base_zero_retorna_zero():
    assert fibfib(0) == 0


# Caminho: if n == 1 -> return 0
def test_r1_base_um_retorna_zero():
    assert fibfib(1) == 0


# Caminho: if n == 2 -> return 1
def test_r1_base_dois_retorna_um():
    assert fibfib(2) == 1


# Caminho recursivo: return fibfib(n-1) + fibfib(n-2) + fibfib(n-3) (n >= 3)
def test_r1_recursao_primeiro_valor_n3():
    # fibfib(3) = fibfib(2) + fibfib(1) + fibfib(0) = 1 + 0 + 0
    assert fibfib(3) == 1


def test_r1_recursao_n4():
    # fibfib(4) = fibfib(3) + fibfib(2) + fibfib(1) = 1 + 1 + 0
    assert fibfib(4) == 2


# Exemplos da docstring (R1)
def test_r1_exemplo_docstring_fibfib_1():
    assert fibfib(1) == 0


def test_r1_exemplo_docstring_fibfib_5():
    assert fibfib(5) == 4


def test_r1_exemplo_docstring_fibfib_8():
    assert fibfib(8) == 24


# Valores-limite ao redor das comparações (n == 0, n == 1, n == 2)
def test_r1_limite_logo_acima_da_base_n3_usa_recursao():
    assert fibfib(3) == 1


@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),
        (1, 0),
        (2, 1),
        (3, 1),
        (4, 2),
        (5, 4),
        (6, 7),
        (7, 13),
        (8, 24),
        (9, 44),
        (10, 81),
    ],
)
def test_r1_sequencia_completa_valores_atuais(n, esperado):
    assert fibfib(n) == esperado


# Entradas inválidas / fora do domínio: o código atual não as trata explicitamente.
# Para n negativo, nenhum if é satisfeito e a recursão não converge; fixamos o
# comportamento atual (RecursionError) para detectar qualquer mudança futura.
@pytest.mark.parametrize("n", [-1, -5])
def test_r1_entrada_negativa_causa_recursion_error(n):
    with pytest.raises(RecursionError):
        fibfib(n)


# Tipos não inteiros: o código não valida tipo. Para float com valor inteiro,
# as comparações com 0, 1, 2 funcionam e o resultado segue a mesma sequência.
def test_r1_float_inteiro_equivalente_ao_inteiro():
    assert fibfib(5.0) == 4


def test_r1_float_nao_inteiro_causa_recursion_error():
    # 2.5 nunca é igual a 0, 1 ou 2 e a recursão não converge.
    with pytest.raises(RecursionError):
        fibfib(2.5)
