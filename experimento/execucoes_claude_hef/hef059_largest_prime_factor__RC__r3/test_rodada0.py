import pytest

from alvo import largest_prime_factor


# ---------------------------------------------------------------------------
# R1 - Comportamento descrito na docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_13195_returns_29():
    # Exemplo da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_docstring_example_2048_returns_2():
    # Exemplo da docstring: 2048 = 2 ** 11
    assert largest_prime_factor(2048) == 2


# ---------------------------------------------------------------------------
# R1 - Caminho do is_prime: k < 2 retorna False (nunca é primo)
# Como j percorre de 2 até n, o ramo k < 2 nunca é atingido pelo laço;
# a fronteira relevante é o menor valor de j (j = 2).
# ---------------------------------------------------------------------------

def test_r1_smallest_valid_input_n_equals_2_returns_2():
    # Menor n permitido pela pré-condição (n > 1); 2 é primo, então o único
    # fator primo é o próprio 2.
    assert largest_prime_factor(2) == 2


def test_r1_n_equals_3_returns_3():
    # 3 é primo e divide a si mesmo; caso de borda logo acima do menor valor.
    assert largest_prime_factor(3) == 3


# ---------------------------------------------------------------------------
# R1 - Caminho `if n % j == 0 and is_prime(j)` verdadeiro e falso
# ---------------------------------------------------------------------------

def test_r1_branch_true_divisor_is_prime_updates_largest():
    # n % j == 0 e j primo: atualiza o maior fator.
    assert largest_prime_factor(6) == 3  # divisores primos: 2, 3


def test_r1_branch_false_divisor_not_prime_is_ignored():
    # n = 4: j = 4 divide n mas não é primo; o resultado deve ser 2.
    assert largest_prime_factor(4) == 2


def test_r1_branch_false_prime_not_divisor_is_ignored():
    # n = 15: 2 e 7 são primos mas não dividem 15 (ramo n % j != 0).
    # Fatores primos reais: 3 e 5 -> maior é 5.
    assert largest_prime_factor(15) == 5


# ---------------------------------------------------------------------------
# R1 - Atualização de `largest = max(largest, j)`
# ---------------------------------------------------------------------------

def test_r1_max_keeps_existing_larger_value_when_smaller_prime_found():
    # Primos aparecem em ordem crescente; o último atualiza o máximo.
    # 30 = 2 * 3 * 5 -> maior é 5, mesmo com 2 e 3 encontrados antes.
    assert largest_prime_factor(30) == 5


def test_r1_max_updates_to_latest_larger_prime():
    # 210 = 2 * 3 * 5 * 7 -> maior fator primo é 7.
    assert largest_prime_factor(210) == 7


# ---------------------------------------------------------------------------
# R1 - Valores-limite de primos e potências
# ---------------------------------------------------------------------------

def test_r1_prime_input_returns_itself():
    # Pré-condição diz que n não é primo, mas o comportamento atual para um
    # primo é devolver o próprio número; fixamos esse comportamento.
    assert largest_prime_factor(13) == 13


def test_r1_power_of_prime_returns_base_prime():
    # 3 ** 4 = 81 -> único fator primo é 3.
    assert largest_prime_factor(81) == 3


def test_r1_square_of_prime_returns_base_prime():
    # 7 ** 2 = 49 -> fator primo 7.
    assert largest_prime_factor(49) == 7


def test_r1_product_of_two_distinct_primes_returns_larger():
    # 2 * 11 = 22 -> maior é 11.
    assert largest_prime_factor(22) == 11


def test_r1_large_composite_returns_largest_prime_factor():
    # 600851475143 é o exemplo clássico do Project Euler: fator primo máximo 6857.
    assert largest_prime_factor(600851475143) == 6857


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual frente à pré-condição n > 1)
# Para n = 0 e n = 1, o laço range(2, n + 1) é vazio e a função devolve 1.
# Para negativos, range também é vazio e a função devolve 1.
# ---------------------------------------------------------------------------

def test_r1_invalid_n_zero_returns_1():
    # Fora da pré-condição (n > 1); comportamento atual: laço vazio -> 1.
    assert largest_prime_factor(0) == 1


def test_r1_invalid_n_one_returns_1():
    # Fora da pré-condição (n > 1); comportamento atual: laço vazio -> 1.
    assert largest_prime_factor(1) == 1


def test_r1_invalid_negative_n_returns_1():
    # Fora da pré-condição; range vazio -> devolve o valor inicial 1.
    assert largest_prime_factor(-7) == 1


# ---------------------------------------------------------------------------
# R1 - Tipo do retorno (fixa que o resultado é int)
# ---------------------------------------------------------------------------

def test_r1_return_type_is_int():
    assert isinstance(largest_prime_factor(13195), int)
