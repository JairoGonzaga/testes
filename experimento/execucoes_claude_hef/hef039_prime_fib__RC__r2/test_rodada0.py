import pytest
from alvo import prime_fib


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (valores documentados)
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
# R1 — Sequência completa de valores (fixa o comportamento além da docstring)
# Fibonacci primos: 2, 3, 5, 13, 89, 233, 1597, 28657, 514229, 433494437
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
def test_r1_sequencia_primeiros_dez_valores(n, esperado):
    assert prime_fib(n) == esperado


# ---------------------------------------------------------------------------
# Caminho: is_prime — p < 2 retorna False (fibonacci 0 e 1 não entram)
# Caminho: is_prime — divisor encontrado retorna False (ex.: 8, 21, 144)
# Caminho: is_prime — laço completo retorna True (primos de Fibonacci)
# Os valores iniciais 0 e 1 e os não primos 1, 2... são tratados internamente;
# o observável é que o primeiro retorno é 2 (primo mais baixo da sequência).
# ---------------------------------------------------------------------------

def test_r1_is_prime_ignora_zero_e_um_retorna_primeiro_fib_primo():
    # 0 e 1 em f não são primos (p < 2 -> False); o primeiro primo é 2 (F3)
    assert prime_fib(1) == 2


def test_r1_is_prime_rejeita_composto_fib_21_e_avanca():
    # F8 = 21 é composto (divisível por 3 e 7); próximo primo de Fib é 89
    # Portanto n=5 deve pular 21 e 34 e 55 e 144 etc.
    assert prime_fib(5) == 89


def test_r1_is_prime_rejeita_composto_fib_8_e_avanca():
    # F6 = 8 é composto (divisível por 2); deve ser ignorado -> n=3 é 5, não 8
    assert prime_fib(3) == 5


# ---------------------------------------------------------------------------
# Caminho: contador n decrementado apenas quando is_prime é True
# Valores-limite: n=1 (primeiro retorno), transição n -> n-1
# ---------------------------------------------------------------------------

def test_r1_contador_decrementa_apenas_em_primos_consecutivos():
    # n=1 -> 2 ; n=2 -> 3 : cada incremento de n avança exatamente um primo de Fib
    assert prime_fib(2) == 3
    assert prime_fib(1) == 2


def test_r1_resultado_monotono_crescente():
    valores = [prime_fib(n) for n in range(1, 8)]
    assert valores == sorted(valores)
    assert len(set(valores)) == len(valores)


# ---------------------------------------------------------------------------
# Caminho: if n == 0 -> return f[-1]
# Limite inferior: n==1 faz o primeiro decremento chegar a 0 ao primeiro primo
# ---------------------------------------------------------------------------

def test_r1_retorno_quando_n_chega_a_zero_no_primeiro_primo():
    assert prime_fib(1) == 2


def test_r1_retorno_quando_n_chega_a_zero_no_segundo_primo():
    assert prime_fib(2) == 3


# ---------------------------------------------------------------------------
# Entradas inválidas / valores-limite fora do domínio documentado
# O código atual não valida n: n<=0 faz n-=1 nunca chegar a 0 com decremento
# consistente; para n=0 o primeiro primo já faz n=-1 e o laço não retorna
# via 'n == 0' antes de crescer indefinidamente. Testes de n<=0 são omitidos
# por não terminarem (comportamento de laço infinito, não fixável com assert).
# ---------------------------------------------------------------------------

def test_r1_n_tipo_inteiro_retorna_int():
    resultado = prime_fib(3)
    assert isinstance(resultado, int)
    assert resultado == 5


def test_r1_resultado_e_primo_de_fibonacci_para_n_1_a_6():
    import math

    def is_prime(p):
        if p < 2:
            return False
        for k in range(2, min(int(math.sqrt(p)) + 1, p - 1)):
            if p % k == 0:
                return False
        return True

    fibs = [0, 1]
    for _ in range(100):
        fibs.append(fibs[-1] + fibs[-2])
    primos_fib = [f for f in fibs if is_prime(f)]
    for n in range(1, 7):
        assert prime_fib(n) == primos_fib[n - 1]
