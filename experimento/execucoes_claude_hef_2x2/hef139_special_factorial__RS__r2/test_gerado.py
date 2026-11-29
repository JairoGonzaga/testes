import pytest
from alvo import special_factorial


def _fact(k):
    r = 1
    for i in range(1, k + 1):
        r *= i
    return r


def _expected(n):
    total = 1
    for k in range(1, n + 1):
        total *= _fact(k)
    return total


# R1 — exemplo da docstring
def test_r1_exemplo_docstring_n4_retorna_288():
    assert special_factorial(4) == 288


# R1 — caminho do laço: n = 1 (uma única iteração), valor-limite inferior válido
def test_r1_n1_uma_iteracao_retorna_1():
    assert special_factorial(1) == 1


# R1 — n = 2 (duas iterações)
def test_r1_n2_retorna_2():
    assert special_factorial(2) == 2


# R1 — n = 3
def test_r1_n3_retorna_12():
    assert special_factorial(3) == 12


# R1 — n = 5
def test_r1_n5_retorna_34560():
    assert special_factorial(5) == 34560


# R1 — n = 6
def test_r1_n6_retorna_24883200():
    assert special_factorial(6) == 24883200


# R1 — valores pequenos consecutivos fixados contra o comportamento atual
@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 1),
        (2, 2),
        (3, 12),
        (4, 288),
        (5, 34560),
        (6, 24883200),
    ],
)
def test_r1_valores_fixados(n, esperado):
    assert special_factorial(n) == esperado


# R1 — fórmula: produto de k! para k de 1 a n (fixa a definição matemática)
@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7])
def test_r1_segue_definicao_produto_dos_fatoriais(n):
    assert special_factorial(n) == _expected(n)


# R1 — recorrência: special_factorial(n) = special_factorial(n-1) * n!
@pytest.mark.parametrize("n", [2, 3, 4, 5, 6])
def test_r1_recorrencia_entre_n_e_n_menos_1(n):
    assert special_factorial(n) == special_factorial(n - 1) * _fact(n)


# R1 — tipo de retorno é int
@pytest.mark.parametrize("n", [1, 2, 4, 6])
def test_r1_retorno_e_inteiro(n):
    assert isinstance(special_factorial(n), int)


# R1 — n = 0 está fora do domínio (n > 0); o código atual retorna 1
# (laço vazio, nenhuma iteração). Fixa o comportamento atual.
def test_r1_n0_fora_do_dominio_retorna_1_comportamento_atual():
    assert special_factorial(0) == 1


# R1 — n negativo está fora do domínio; o laço não executa e retorna 1
@pytest.mark.parametrize("n", [-1, -5])
def test_r1_n_negativo_fora_do_dominio_retorna_1_comportamento_atual(n):
    assert special_factorial(n) == 1


# R1 — crescimento estritamente monotônico para n >= 1 (fixa o caminho do laço)
def test_r1_crescimento_monotonico_para_n_positivo():
    valores = [special_factorial(n) for n in range(1, 8)]
    assert all(a < b for a, b in zip(valores, valores[1:]))
