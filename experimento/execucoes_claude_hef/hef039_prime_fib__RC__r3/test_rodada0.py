import pytest
from alvo import prime_fib


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring: n-ésimo Fibonacci que também é primo
# ---------------------------------------------------------------------------

def test_r1_docstring_n1_retorna_2():
    assert prime_fib(1) == 2


def test_r1_docstring_n2_retorna_3():
    assert prime_fib(2) == 3


def test_r1_docstring_n3_retorna_5():
    assert prime_fib(3) == 5


def test_r1_docstring_n4_retorna_13():
    assert prime_fib(4) == 13


def test_r1_docstring_n5_retorna_89():
    assert prime_fib(5) == 89


# ---------------------------------------------------------------------------
# R1 - Sequência completa de valores (fixa o comportamento além da docstring)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 2),
        (2, 3),
        (3, 5),
        (4, 13),
        (5, 89),
        (6, 233),
        (7, 1597),
        (8, 28657),
        (9, 514229),
        (10, 433494437),
    ],
)
def test_r1_sequencia_valores_esperados(n, esperado):
    assert prime_fib(n) == esperado


# ---------------------------------------------------------------------------
# R1 - Caminho do if de primalidade (if p < 2) e laço de busca:
# o primeiro primo de Fibonacci não é 0 nem 1 (ambos < 2 são descartados),
# portanto o resultado para n=1 deve ser 2, não 0 nem 1.
# ---------------------------------------------------------------------------

def test_r1_ignora_fib_0_e_1_nao_primos_resultado_maior_que_1():
    assert prime_fib(1) > 1


def test_r1_primeiro_resultado_e_o_primeiro_primo_de_fibonacci():
    assert prime_fib(1) == 2


# ---------------------------------------------------------------------------
# R1 - Caminho de retorno: decremento de n e condição n == 0
# Valores-limite do contador: a cada primo encontrado n diminui 1.
# Verifica que resultados são estritamente crescentes (cada n retorna um
# primo de Fibonacci maior que o anterior).
# ---------------------------------------------------------------------------

def test_r1_resultados_estritamente_crescentes():
    valores = [prime_fib(n) for n in range(1, 8)]
    assert valores == sorted(valores)
    assert len(set(valores)) == len(valores)


def test_r1_resultado_n_e_sempre_primo_de_fibonacci():
    primos_fib_esperados = {2, 3, 5, 13, 89, 233, 1597, 28657, 514229, 433494437}
    for n in range(1, 11):
        assert prime_fib(n) in primos_fib_esperados


# ---------------------------------------------------------------------------
# R1 - Limite do laço for de primalidade: range(2, min(sqrt(p)+1, p-1)).
# Números primos pequenos e compostos de Fibonacci não devem ser aceitos
# (ex.: 8, 21, 34 são Fibonacci compostos e não devem aparecer como resultado).
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("composto_fib", [8, 21, 34, 55, 144, 610])
def test_r1_fibonacci_compostos_nao_sao_retornados(composto_fib):
    for n in range(1, 11):
        assert prime_fib(n) != composto_fib


def test_r1_menor_primo_de_fibonacci_considerado_primo():
    # 2 é o menor primo de Fibonacci (p=2 testa o caso p - 1 = 1 do range)
    assert prime_fib(1) == 2


# ---------------------------------------------------------------------------
# Entradas inválidas / limite inferior do contador
# O código atual não valida n: n=0 e negativos NÃO são tratados explicitamente.
# Fixamos o comportamento atual: n <= 0 nunca decrementa até 0 a partir de
# um valor positivo, então o laço não termina (loop infinito) para n <= 0,
# portanto não testamos chamadas que travariam; documentamos o limite.
# ---------------------------------------------------------------------------

def test_r1_n_nao_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        prime_fib("3")


def test_r1_n_none_levanta_erro():
    with pytest.raises(TypeError):
        prime_fib(None)


