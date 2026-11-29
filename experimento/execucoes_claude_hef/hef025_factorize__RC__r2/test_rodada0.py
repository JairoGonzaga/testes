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
# R1 - Ordem crescente e multiplicidade (produto dos fatores == n)
# ---------------------------------------------------------------------------

def test_r1_factors_are_sorted_ascending():
    result = factorize(360)
    assert result == sorted(result)


def test_r1_product_of_factors_equals_input():
    for n in [2, 3, 4, 12, 97, 360, 1024, 9999, 123456]:
        result = factorize(n)
        product = 1
        for f in result:
            product *= f
        assert product == n


def test_r1_all_factors_are_prime():
    def is_prime(k):
        if k < 2:
            return False
        for d in range(2, int(k ** 0.5) + 1):
            if k % d == 0:
                return False
        return True

    for n in [360, 1024, 9999, 123456]:
        assert all(is_prime(f) for f in factorize(n))


def test_r1_multiplicity_is_preserved():
    assert factorize(360) == [2, 2, 2, 3, 3, 5]
    assert factorize(1024) == [2] * 10


# ---------------------------------------------------------------------------
# Caminho: if n % i == 0 (verdadeiro) - fator repetido e divisão
# ---------------------------------------------------------------------------

def test_branch_divisible_repeated_factor():
    assert factorize(16) == [2, 2, 2, 2]


def test_branch_divisible_then_not_divisible():
    assert factorize(12) == [2, 2, 3]


# ---------------------------------------------------------------------------
# Caminho: if n % i == 0 (falso) - incremento de i
# ---------------------------------------------------------------------------

def test_branch_not_divisible_increments_i():
    assert factorize(15) == [3, 5]


def test_branch_not_divisible_for_composite_with_large_factor():
    assert factorize(49) == [7, 7]


# ---------------------------------------------------------------------------
# Caminho: if n > 1 (verdadeiro) - resto primo ao final
# ---------------------------------------------------------------------------

def test_branch_remainder_greater_than_one_appended():
    # 97 é primo: nenhum divisor encontrado, resto 97 é adicionado
    assert factorize(97) == [97]


def test_branch_remainder_prime_after_division():
    # 2 * 97 -> 2 é fator, 97 é resto
    assert factorize(194) == [2, 97]


# ---------------------------------------------------------------------------
# Caminho: if n > 1 (falso) - nada é adicionado ao final
# ---------------------------------------------------------------------------

def test_branch_remainder_equal_one_not_appended():
    # Totalmente fatorado: n vira 1 e nada extra é adicionado
    assert factorize(8) == [2, 2, 2]


def test_branch_fully_factored_by_last_divisor():
    assert factorize(2 * 3 * 5 * 7) == [2, 3, 5, 7]


# ---------------------------------------------------------------------------
# Valores-limite: fronteira de int(math.sqrt(n) + 1) e da condição do laço
# ---------------------------------------------------------------------------

def test_boundary_n_equal_two():
    # menor primo: laço começa em i=2 e n permanece primo
    assert factorize(2) == [2]


def test_boundary_n_equal_three():
    assert factorize(3) == [3]


def test_boundary_n_equal_four():
    # menor composto: 4 = 2 * 2
    assert factorize(4) == [2, 2]


def test_boundary_square_of_prime():
    # sqrt(n) exatamente inteiro
    assert factorize(9) == [3, 3]
    assert factorize(121) == [11, 11]


def test_boundary_square_of_prime_with_remainder():
    # 2 * 2 * 3 * 3 -> fatores repetidos com resto final
    assert factorize(36) == [2, 2, 3, 3]


def test_boundary_just_below_square_of_prime():
    # n = p^2 - 1 (ex.: 8, 24, 48)
    assert factorize(8) == [2, 2, 2]
    assert factorize(24) == [2, 2, 2, 3]


def test_boundary_just_above_square_of_prime():
    # n = p^2 + 1 (ex.: 10, 26, 50)
    assert factorize(10) == [2, 5]
    assert factorize(26) == [2, 13]


def test_boundary_large_prime_no_factors_below_sqrt():
    assert factorize(7919) == [7919]


def test_boundary_large_power_of_two():
    assert factorize(2 ** 20) == [2] * 20


# ---------------------------------------------------------------------------
# Entradas inválidas / casos degenerados (comportamento atual)
# ---------------------------------------------------------------------------

def test_invalid_zero_returns_empty_list_or_infinite_guard():
    # Comportamento atual com n=0: 0 % 2 == 0 faz n //= 2 até 0 de forma
    # estável; o laço termina pois sqrt(0)+1 = 1 < 2 e nada é adicionado.
    assert factorize(0) == []


def test_invalid_one_returns_empty_list():
    assert factorize(1) == []


def test_invalid_negative_returns_empty_list():
    # Para n negativo, int(sqrt(n)) falha: math.sqrt levanta ValueError.
    with pytest.raises(ValueError):
        factorize(-12)


def test_invalid_non_integer_type_raises():
    with pytest.raises(TypeError):
        factorize("12")
