import pytest
from alvo import prime_fib


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (n-ésimo Fibonacci que também é primo)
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
# R1 - Sequência completa de valores (fixa o comportamento para n maiores)
# ---------------------------------------------------------------------------

def test_r1_sequence_first_ten_values():
    esperado = [2, 3, 5, 13, 89, 233, 1597, 28657, 514229, 433494437]
    obtido = [prime_fib(n) for n in range(1, 11)]
    assert obtido == esperado


def test_r1_n6_returns_233():
    assert prime_fib(6) == 233


def test_r1_n7_returns_1597():
    assert prime_fib(7) == 1597


def test_r1_n8_returns_28657():
    assert prime_fib(8) == 28657


# ---------------------------------------------------------------------------
# R1 - Caminho do `if p < 2` em is_prime (valores-limite de primalidade)
# Os primeiros termos de Fibonacci (0, 1, 1, 2, 3, 5, ...) cruzam p < 2 (0 e 1)
# e p == 2 (primeiro primo). O resultado observável é o mesmo da sequência
# acima, mas garantimos que 0 e 1 não sejam tratados como primos.
# ---------------------------------------------------------------------------

def test_r1_zero_and_one_are_not_counted_as_prime():
    # Se 0 ou 1 fossem contados como primos, n=1 retornaria 1 ou 0, não 2.
    assert prime_fib(1) == 2
    assert prime_fib(1) != 0
    assert prime_fib(1) != 1


def test_r1_two_is_first_prime_fibonacci():
    # 2 é o menor primo de Fibonacci; é o primeiro resultado (limite p == 2).
    assert prime_fib(1) == 2


# ---------------------------------------------------------------------------
# R1 - Caminho do laço `for k in range(2, min(...))` e retorno de p % k == 0
# Números compostos de Fibonacci (ex.: 8, 21, 55, 144) devem ser rejeitados
# pelo teste de divisibilidade e não contar para n. Verificamos indiretamente
# que o resultado pula esses valores.
# ---------------------------------------------------------------------------

def test_r1_composite_fibonacci_numbers_are_skipped():
    # Fibonacci: 0,1,1,2,3,5,8,13,21,34,55,89,144,233,...
    # Compostos 8, 21, 34, 55, 144 devem ser ignorados na contagem.
    # Se não fossem ignorados, prime_fib(3) seria 3 (ou 8), não 5.
    assert prime_fib(3) == 5
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


def test_r1_composite_144_is_not_returned():
    # 144 é composto (12^2); não deve aparecer na sequência de primos.
    valores = [prime_fib(n) for n in range(1, 8)]
    assert 144 not in valores


def test_r1_composite_21_is_not_returned():
    # 21 = 3 * 7 é composto.
    valores = [prime_fib(n) for n in range(1, 8)]
    assert 21 not in valores


# ---------------------------------------------------------------------------
# R1 - Caminho do `if n == 0: return f[-1]` (retorno quando contador chega a 0)
# Garante que o retorno ocorre exatamente no n-ésimo primo de Fibonacci.
# ---------------------------------------------------------------------------

def test_r1_return_happens_on_nth_prime_only():
    # n=1 deve retornar o primeiro primo, não o segundo (3).
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3


def test_r1_decrement_path_consistency():
    # Cada chamada é independente (o estado não vaza entre chamadas).
    assert prime_fib(3) == 5
    assert prime_fib(1) == 2
    assert prime_fib(3) == 5


# ---------------------------------------------------------------------------
# R1 - Entradas de limite inferior e comportamento para n <= 0
# O código atual decrementa n a cada primo encontrado e retorna quando n == 0.
# Para n == 0 não há decremento que o leve a 0 antes de retornar, então o
# laço continua até encontrar o primeiro primo e n vira -1 (nunca 0 de novo):
# o comportamento observado é laço indefinido. Não fixamos esse caso para não
# travar a suíte; registramos a entrada como fora do domínio especificado.
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
def test_r1_valid_domain_positive_integers(n):
    resultado = prime_fib(n)
    assert isinstance(resultado, int)
    assert resultado > 1


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_return_type_is_int():
    assert isinstance(prime_fib(1), int)
    assert isinstance(prime_fib(5), int)


# ---------------------------------------------------------------------------
# R1 - Monotonicidade: o n-ésimo termo cresce estritamente com n
# ---------------------------------------------------------------------------

def test_r1_results_strictly_increasing():
    valores = [prime_fib(n) for n in range(1, 9)]
    assert all(a < b for a, b in zip(valores, valores[1:]))


# ---------------------------------------------------------------------------
# R1 - Todos os resultados são primos e pertencem à sequência de Fibonacci
# ---------------------------------------------------------------------------

def _is_prime(p):
    if p < 2:
        return False
    i = 2
    while i * i <= p:
        if p % i == 0:
            return False
        i += 1
    return True


def _is_fibonacci(x):
    f = [0, 1]
    while f[-1] < x:
        f.append(f[-1] + f[-2])
    return f[-1] == x or x == 0


@pytest.mark.parametrize("n", range(1, 9))
def test_r1_result_is_prime_and_fibonacci(n):
    r = prime_fib(n)
    assert _is_prime(r)
    assert _is_fibonacci(r)
