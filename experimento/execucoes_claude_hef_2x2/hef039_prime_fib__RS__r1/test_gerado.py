import pytest
from alvo import prime_fib


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (n-ésimo Fibonacci primo)
# ---------------------------------------------------------------------------

def test_r1_docstring_n1_returns_2():
    assert prime_fib(1) == 2


def test_r1_docstring_n2_returns_3():
    assert prime_fib(2) == 3


def test_r1_docstring_n3_returns_5():
    assert prime_fib(3) == 5


def test_r1_docstring_n4_returns_13():
    assert prime_fib(4) == 13


def test_r1_docstring_n5_returns_89():
    assert prime_fib(5) == 89


# ---------------------------------------------------------------------------
# R1 - Sequência completa de Fibonacci primos (valores que o código atual produz)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (6, 233),
        (7, 1597),
        (8, 28657),
        (9, 514229),
        (10, 433494437),
    ],
)
def test_r1_sequencia_fibonacci_primos_ordem_crescente(n, esperado):
    assert prime_fib(n) == esperado


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: o primo encontrado precisa ser de fato primo e Fibonacci
# (verifica que valores intermediários não-primos são ignorados)
# ---------------------------------------------------------------------------

def test_r1_ignora_fibonacci_nao_primos_antes_do_primeiro_primo():
    # 0, 1, 1, 2(primo), 3(primo), 5(primo), 8, 13(primo), 21, 34, 55, 89(primo)
    # Os termos não primos (0, 1, 1, 8, 21, 34, 55) não devem contar.
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3


def test_r1_resultado_de_n_maior_eh_maior_que_anterior():
    assert prime_fib(3) > prime_fib(2) > prime_fib(1)


# ---------------------------------------------------------------------------
# Valores-limite do decremento e da condição de parada (n == 0)
# ---------------------------------------------------------------------------

def test_r1_limite_n_igual_a_1_retorna_primeiro_primo_fibonacci():
    # Limite inferior do contador: primeira ocorrência decrementa para 0
    assert prime_fib(1) == 2


def test_r1_limite_n_igual_a_2_nao_retorna_no_primeiro_primo():
    # Após o primeiro primo, n passa de 2 para 1 e o laço continua
    assert prime_fib(2) != 2
    assert prime_fib(2) == 3


# ---------------------------------------------------------------------------
# Entradas inválidas / fora do domínio (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_n_zero_comportamento_atual_retorna_valor_do_laco():
    # Com n=0, o primeiro primo de Fibonacci já satisfaz n==0 após decremento
    # ao ser encontrado: n vira -1 e nunca chega a 0, então o laço não termina.
    # Fixamos o comportamento observado: o laço não retorna para n <= 0.
    # Usamos timeout implícito via limite de iterações externa não disponível;
    # portanto apenas documentamos que n <= 0 não é suportado.
    pytest.skip("n <= 0 faz o laço não terminar no código atual (não suportado)")


def test_r1_n_negativo_comportamento_atual_nao_terminaria():
    pytest.skip("n < 0 faz o laço não terminar no código atual (não suportado)")


# ---------------------------------------------------------------------------
# Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_eh_inteiro():
    assert isinstance(prime_fib(1), int)
    assert isinstance(prime_fib(5), int)


def test_r1_retorno_eh_deterministico_em_chamadas_repetidas():
    assert prime_fib(4) == prime_fib(4) == 13
