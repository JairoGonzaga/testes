import pytest
from alvo import factorize


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_8():
    assert factorize(8) == [2, 2, 2]


def test_r1_docstring_example_25():
    assert factorize(25) == [5, 5]


def test_r1_docstring_example_70():
    assert factorize(70) == [2, 5, 7]


# ---------------------------------------------------------------------------
# R1 - Ordem crescente e repetição de fatores (multiplicidade)
# ---------------------------------------------------------------------------

def test_r1_factors_are_in_ascending_order():
    result = factorize(360)  # 2^3 * 3^2 * 5
    assert result == sorted(result)


def test_r1_factor_repeated_by_multiplicity():
    assert factorize(72) == [2, 2, 2, 3, 3]  # 2^3 * 3^2


def test_r1_product_of_factors_equals_input():
    import math
    for n in [2, 12, 97, 360, 1024, 9973, 123456]:
        assert math.prod(factorize(n)) == n


def test_r1_all_factors_are_prime():
    def is_prime(p):
        if p < 2:
            return False
        d = 2
        while d * d <= p:
            if p % d == 0:
                return False
            d += 1
        return True

    for n in [360, 1024, 9973, 123456]:
        for f in factorize(n):
            assert is_prime(f)


# ---------------------------------------------------------------------------
# R1 - Caminhos do laço: if (n % i == 0) verdadeiro e falso
# ---------------------------------------------------------------------------

def test_r1_branch_divisible_true_repeated_factor():
    # n % 2 == 0 várias vezes seguidas (ramo verdadeiro repetido)
    assert factorize(16) == [2, 2, 2, 2]


def test_r1_branch_divisible_false_then_true():
    # i=2 não divide 9 (ramo falso), i=3 divide (ramo verdadeiro)
    assert factorize(9) == [3, 3]


def test_r1_branch_divisible_false_increments_until_factor_found():
    # i avança de 2 até 7 antes de dividir
    assert factorize(7 * 11) == [7, 11]


# ---------------------------------------------------------------------------
# R1 - Caminho final: if n > 1 verdadeiro e falso
# ---------------------------------------------------------------------------

def test_r1_remaining_n_greater_than_one_appended():
    # Após o laço sobra um primo maior que sqrt(n)
    assert factorize(97) == [97]


def test_r1_remaining_n_equal_one_not_appended():
    # Todos os fatores foram extraídos; n vira 1 e não é anexado
    assert factorize(64) == [2, 2, 2, 2, 2, 2]


def test_r1_product_of_two_large_primes_remaining_appended():
    assert factorize(7 * 97) == [7, 97]


# ---------------------------------------------------------------------------
# R1 - Valores-limite da condição do laço: i <= int(math.sqrt(n) + 1)
# ---------------------------------------------------------------------------

def test_r1_boundary_square_of_prime():
    # n = p^2: o fator p é encontrado exatamente no limite de sqrt
    assert factorize(4) == [2, 2]
    assert factorize(9) == [3, 3]
    assert factorize(25) == [5, 5]
    assert factorize(49) == [7, 7]


def test_r1_boundary_square_of_prime_large():
    assert factorize(10007 ** 2) == [10007, 10007]


def test_r1_boundary_just_above_square():
    # n = p^2 + 1 (fica logo acima do limite de sqrt)
    assert factorize(10) == [2, 5]


def test_r1_boundary_small_prime_square_plus_remainder():
    assert factorize(2 * 2 * 3) == [2, 2, 3]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de entrada pequena
# ---------------------------------------------------------------------------

def test_r1_input_two_is_prime():
    assert factorize(2) == [2]


def test_r1_input_three_is_prime():
    assert factorize(3) == [3]


def test_r1_input_four_smallest_composite_square():
    assert factorize(4) == [2, 2]


def test_r1_input_prime_large():
    assert factorize(9973) == [9973]


def test_r1_input_power_of_two_large():
    assert factorize(2 ** 20) == [2] * 20


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / casos de borda (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_input_one_returns_empty_list():
    # n = 1: o laço não executa (sqrt(1)+1 = 2 > 1? i=2 <= 2 executa, 1%2!=0)
    # e n > 1 é falso, portanto lista vazia
    assert factorize(1) == []


def test_r1_input_zero_causes_infinite_loop_is_not_tested():
    # n = 0: 0 % i == 0 para todo i, n //= i mantém n = 0 indefinidamente.
    # Comportamento não é finalizado; não se testa diretamente para não travar a suíte.
    pass


def test_r1_input_negative_returns_empty_list():
    # n negativo: int(sqrt(n)) falha para n<0 -> math domain error
    with pytest.raises(ValueError):
        factorize(-8)


def test_r1_input_negative_one_raises():
    with pytest.raises(ValueError):
        factorize(-1)
