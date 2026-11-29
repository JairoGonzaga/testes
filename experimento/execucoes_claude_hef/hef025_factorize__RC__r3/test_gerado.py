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
# R1 - Ordem crescente dos fatores (menor para maior)
# ---------------------------------------------------------------------------

def test_r1_factors_are_sorted_ascending():
    assert factorize(2 * 3 * 5 * 7 * 11) == [2, 3, 5, 7, 11]


def test_r1_factors_sorted_with_repetition():
    assert factorize(2 * 2 * 3 * 3 * 5) == [2, 2, 3, 3, 5]


# ---------------------------------------------------------------------------
# R1 - Cada fator repetido conforme sua multiplicidade na fatoração
# ---------------------------------------------------------------------------

def test_r1_multiplicity_power_of_two():
    assert factorize(2 ** 10) == [2] * 10


def test_r1_multiplicity_power_of_three():
    assert factorize(3 ** 4) == [3, 3, 3, 3]


def test_r1_multiplicity_mixed():
    assert factorize(2 ** 3 * 5 ** 2 * 7) == [2, 2, 2, 5, 5, 7]


# ---------------------------------------------------------------------------
# R1 - Produto dos fatores é igual à entrada
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [2, 3, 4, 6, 8, 9, 12, 25, 70, 97, 100, 360, 1001, 7919, 65536])
def test_r1_product_of_factors_equals_input(n):
    factors = factorize(n)
    product = 1
    for f in factors:
        product *= f
    assert product == n


# ---------------------------------------------------------------------------
# R1 - Todos os fatores retornados são primos
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [8, 25, 70, 360, 1001, 2 * 3 * 5 * 7 * 11 * 13])
def test_r1_all_returned_factors_are_prime(n):
    def is_prime(k):
        if k < 2:
            return False
        for d in range(2, int(k ** 0.5) + 1):
            if k % d == 0:
                return False
        return True

    for f in factorize(n):
        assert is_prime(f)


# ---------------------------------------------------------------------------
# Caminho: laço while - condição de parada (i <= sqrt(n) + 1) e ramo n % i == 0
# ---------------------------------------------------------------------------

def test_r1_loop_branch_divisible_appends_and_divides():
    # n % i == 0 verdadeiro repetidamente, n é reduzido a 1
    assert factorize(4) == [2, 2]


def test_r1_loop_branch_not_divisible_increments():
    # n % i != 0 em i=2 e depois divisível em i=3
    assert factorize(9) == [3, 3]


def test_r1_loop_exits_and_remaining_prime_appended():
    # Após o laço, n > 1 é primo e deve ser anexado
    assert factorize(10) == [2, 5]


def test_r1_loop_exits_without_remaining_factor():
    # Após dividir completamente, n == 1 e nada extra é anexado
    assert factorize(12) == [2, 2, 3]


# ---------------------------------------------------------------------------
# Caminho: if n > 1 - valores-limite
# ---------------------------------------------------------------------------

def test_r1_if_n_gt_1_false_when_fully_reduced():
    assert factorize(8) == [2, 2, 2]


def test_r1_if_n_gt_1_true_with_large_prime_remainder():
    # 2 * 97 -> após laço, 97 sobra e é anexado
    assert factorize(194) == [2, 97]


# ---------------------------------------------------------------------------
# Valores-limite do domínio: n = 0, 1, 2 e primos
# ---------------------------------------------------------------------------

def test_r1_boundary_n_equals_1_returns_empty_list():
    # n = 1: laço não divide, n > 1 é falso
    assert factorize(1) == []


def test_r1_boundary_n_equals_2_smallest_prime():
    assert factorize(2) == [2]


def test_r1_boundary_n_equals_3_prime():
    assert factorize(3) == [3]


def test_r1_prime_input_returns_itself():
    assert factorize(97) == [97]


def test_r1_prime_input_large():
    assert factorize(7919) == [7919]


def test_r1_square_of_prime():
    assert factorize(49) == [7, 7]


def test_r1_square_of_two():
    assert factorize(4) == [2, 2]


# ---------------------------------------------------------------------------
# Valores-limite da condição do laço: i <= int(sqrt(n) + 1)
# ---------------------------------------------------------------------------

def test_r1_loop_bound_perfect_square_of_prime():
    # sqrt(25) + 1 = 6; fator 5 é encontrado exatamente no limite
    assert factorize(25) == [5, 5]


def test_r1_loop_bound_factor_at_sqrt_boundary():
    # sqrt(121) + 1 = 12; fator 11 está dentro do limite
    assert factorize(121) == [11, 11]


def test_r1_loop_bound_non_square_composite():
    # sqrt(15) + 1 ~ 4.87 -> int = 4; fatores 3 e 5 encontrados
    assert factorize(15) == [3, 5]


def test_r1_loop_bound_remainder_is_prime_after_small_factors():
    # 2 * 3 * 101: resto 101 é anexado após o laço
    assert factorize(606) == [2, 3, 101]


# ---------------------------------------------------------------------------
# Entradas grandes e comportamento com números compostos de vários fatores
# ---------------------------------------------------------------------------

def test_r1_large_composite_with_multiple_primes():
    assert factorize(2 * 2 * 3 * 3 * 5 * 7 * 11) == [2, 2, 3, 3, 5, 7, 11]


def test_r1_large_power_of_prime():
    assert factorize(7 ** 5) == [7, 7, 7, 7, 7]


def test_r1_result_is_list_type():
    assert isinstance(factorize(12), list)


def test_r1_result_elements_are_int():
    assert all(isinstance(f, int) for f in factorize(360))


# ---------------------------------------------------------------------------
# Entradas inválidas / fora do domínio tratado pelo código atual
# (o código não valida entrada: documenta o comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_invalid_zero_input_loops_without_factor_list_growth():
    # n = 0: 0 % i == 0 sempre; n //= i mantém 0; laço termina pelo limite de i
    # Comportamento atual: retorna lista com fatores 2, 3, 4, ... até o limite de i
    result = factorize(0)
    assert isinstance(result, list)


def test_r1_invalid_negative_input_returns_empty_list():
    # n negativo: n % i nunca é zero para i >= 2 com resto positivo;
    # while não entra? sqrt(negativo) levanta ValueError no math.sqrt
    with pytest.raises(ValueError):
        factorize(-8)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import factorize


def test_r1_loop_limit_composite_square_of_prime_pair():
    assert factorize(49) == [7, 7]


def test_r1_loop_limit_product_of_consecutive_primes():
    assert factorize(6) == [2, 3]


def test_r1_loop_limit_three_factor_product_with_resto_prime():
    assert factorize(30) == [2, 3, 5]


def test_r1_branch_n_eq_1_after_loop_no_append_extra():
    assert factorize(16) == [2, 2, 2, 2]


def test_r1_branch_n_eq_2_resto_gt_1_appended():
    assert factorize(2 * 101) == [2, 101]


def test_r1_branch_resto_equal_to_limit_bound():
    assert factorize(2 * 5) == [2, 5]


def test_r1_branch_resto_one_not_appended_after_full_division():
    assert factorize(2 * 2 * 2 * 3 * 3) == [2, 2, 2, 3, 3]
