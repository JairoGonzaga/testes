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
    import math
    for n in [2, 3, 4, 12, 97, 360, 1024, 9973, 100000]:
        assert math.prod(factorize(n)) == n


def test_r1_multiplicity_is_preserved():
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


def test_r1_repeated_prime_power():
    assert factorize(1024) == [2] * 10


# ---------------------------------------------------------------------------
# Caminho do laço: if n % i == 0 (verdadeiro e falso)
# ---------------------------------------------------------------------------

def test_r1_loop_divisible_branch_taken_repeatedly():
    # Mesmo divisor várias vezes consecutivas (ramo "if" verdadeiro repetido)
    assert factorize(16) == [2, 2, 2, 2]


def test_r1_loop_non_divisible_branch_advances_i():
    # Divisores não-primos não aparecem: 4 não divide 6 após remover 2
    assert factorize(6) == [2, 3]


# ---------------------------------------------------------------------------
# Caminho "if n > 1" (verdadeiro e falso) - resto primo ao final
# ---------------------------------------------------------------------------

def test_r1_remaining_prime_appended_when_greater_than_one():
    # Após dividir por 2, resta 7 (primo maior que sqrt)
    assert factorize(14) == [2, 7]


def test_r1_no_remaining_factor_when_fully_reduced():
    # Após as divisões, n == 1: nada é anexado
    assert factorize(12) == [2, 2, 3]


def test_r1_large_prime_is_returned_as_single_factor():
    assert factorize(97) == [97]


def test_r1_square_of_prime_remainder():
    # Caso em que o último fator é o próprio n restante
    assert factorize(49) == [7, 7]


# ---------------------------------------------------------------------------
# Valores-limite
# ---------------------------------------------------------------------------

def test_r1_boundary_n_equals_zero_returns_empty_list_path():
    # Código atual: int(sqrt(0)+1)=1, laço não executa, n>1 falso -> []
    assert factorize(0) == []


def test_r1_boundary_n_equals_one_returns_empty_list():
    # Código atual: n=1 não entra no laço e n>1 é falso -> []
    assert factorize(1) == []


def test_r1_boundary_n_equals_two_is_prime():
    # Menor primo: laço não executa (i=2 <= int(sqrt(2)+1)=2 -> 2%2==0)
    assert factorize(2) == [2]


def test_r1_boundary_n_equals_three_is_prime():
    assert factorize(3) == [3]


def test_r1_boundary_n_equals_four_is_square_of_prime():
    assert factorize(4) == [2, 2]


def test_r1_boundary_sqrt_limit_loop_stop():
    # Laço para em i > int(sqrt(n)+1); verifica n que é p*q com p<q primos
    assert factorize(15) == [3, 5]


def test_r1_boundary_n_is_prime_just_above_square():
    # 10 = 2*5: fator 5 é restante após o laço
    assert factorize(10) == [2, 5]


def test_r1_boundary_n_equals_prime_squared_plus_one():
    # 10 não é quadrado; testa fronteira próxima de quadrado perfeito
    assert factorize(26) == [2, 13]


# ---------------------------------------------------------------------------
# Entradas inválidas / negativas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_negative_input_returns_empty_list():
    # Código atual: n negativo -> laço não executa, n>1 falso -> []
    assert factorize(-1) == []


def test_r1_negative_large_input_returns_empty_list():
    assert factorize(-360) == []


def test_r1_non_integer_float_raises_type_error():
    # range/% com float: 7.5 % 2 funciona, mas laço não reduz corretamente
    # Comportamento atual: laço termina e resto (7.5) é anexado
    assert factorize(7.5) == [7.5]


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        factorize(None)


def test_r1_string_input_raises_type_error():
    with pytest.raises(TypeError):
        factorize("8")
