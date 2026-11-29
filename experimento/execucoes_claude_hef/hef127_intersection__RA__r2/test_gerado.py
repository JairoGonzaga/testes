import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (samples)
# ---------------------------------------------------------------------------

def test_r1_sample_adjacent_intervals_no_intersection_point():
    # (1,2) e (2,3) se tocam em 2: length = 0 -> não é primo -> "NO"
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_sample_partial_overlap_negative_numbers():
    # intersecção (0,1): length = 1 -> não é primo -> "NO"
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_sample_prime_length_with_negative_intervals():
    # intersecção (-3,-1): length = 2 -> primo -> "YES"
    assert intersection((-3, -1), (-5, 5)) == "YES"


# ---------------------------------------------------------------------------
# R1 — Exemplo da docstring (1,3) e (2,4): intersecção (2,3), length 1 -> "NO"
# ---------------------------------------------------------------------------

def test_r1_docstring_example_length_one_is_not_prime():
    assert intersection((1, 3), (2, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Caminho: length > 0 e is_prime(length) == True -> "YES"
# ---------------------------------------------------------------------------

def test_r1_yes_when_length_is_prime_two():
    # length = 2 (menor primo, caso especial num == 2)
    assert intersection((0, 2), (0, 5)) == "YES"


def test_r1_yes_when_length_is_prime_three():
    # length = 3, primo ímpar (passa pelo laço sem retornar False)
    assert intersection((0, 3), (0, 10)) == "YES"


def test_r1_yes_when_length_is_prime_five():
    assert intersection((10, 20), (5, 15)) == "YES"  # l=10, r=15 -> length 5


def test_r1_yes_when_length_is_prime_seven():
    assert intersection((0, 7), (-5, 100)) == "YES"


def test_r1_yes_when_length_is_prime_thirteen_large_value():
    assert intersection((0, 13), (0, 13)) == "YES"


def test_r1_yes_identical_intervals_prime_length():
    assert intersection((-2, 1), (-2, 1)) == "YES"  # length = 3


# ---------------------------------------------------------------------------
# R1 — Caminho: length > 0 e is_prime(length) == False -> "NO"
# ---------------------------------------------------------------------------

def test_r1_no_when_length_is_composite_four():
    assert intersection((0, 4), (0, 10)) == "NO"


def test_r1_no_when_length_is_composite_six():
    assert intersection((0, 6), (-3, 3 + 10)) == "NO"


def test_r1_no_when_length_is_composite_nine():
    assert intersection((0, 9), (0, 9)) == "NO"


def test_r1_no_when_length_is_one():
    # length = 1 -> is_prime retorna False (caso num == 1)
    assert intersection((0, 1), (0, 5)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Caminho: length <= 0 (intervalos sem intersecção) -> "NO"
# ---------------------------------------------------------------------------

def test_r1_no_when_intervals_are_disjoint_first_left():
    assert intersection((0, 1), (5, 10)) == "NO"


def test_r1_no_when_intervals_are_disjoint_second_left():
    assert intersection((5, 10), (0, 1)) == "NO"


def test_r1_no_when_intervals_disjoint_negative_numbers():
    assert intersection((-10, -5), (-3, 0)) == "NO"


def test_r1_no_when_intervals_are_disjoint_with_prime_gap():
    # Distância 7 entre intervalos: length negativo, não deve virar "YES"
    assert intersection((0, 2), (9, 20)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Valores-limite de length (length == 0 e length == 1 / 2)
# ---------------------------------------------------------------------------

def test_r1_boundary_length_zero_touching_at_end_point():
    # l = r = 2 -> length = 0 -> condição length > 0 falha -> "NO"
    assert intersection((0, 2), (2, 5)) == "NO"


def test_r1_boundary_length_zero_touching_at_start_point():
    assert intersection((2, 5), (0, 2)) == "NO"


def test_r1_boundary_length_exactly_two_is_yes():
    # menor valor de length que é primo e > 0
    assert intersection((0, 2), (0, 2)) == "YES"


def test_r1_boundary_length_just_below_two_is_no():
    # length = 1 (imediatamente abaixo do primeiro primo)
    assert intersection((0, 1), (0, 1)) == "NO"


def test_r1_boundary_negative_length_by_one_is_no():
    # l = 3, r = 2 -> length = -1
    assert intersection((0, 2), (3, 10)) == "NO"


def test_r1_boundary_length_zero_identical_single_point():
    # Intervalos degenerados (start == end) que coincidem: length = 0
    assert intersection((4, 4), (4, 4)) == "NO"


def test_r1_boundary_degenerate_point_inside_interval():
    # Ponto (3,3) dentro de (0,10): length = 0 -> "NO"
    assert intersection((3, 3), (0, 10)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Ordem dos argumentos (simetria da intersecção)
# ---------------------------------------------------------------------------

def test_r1_symmetry_swapping_intervals_yields_same_result():
    assert intersection((-3, -1), (-5, 5)) == intersection((-5, 5), (-3, -1))


def test_r1_symmetry_swapping_composite_case():
    assert intersection((1, 3), (2, 4)) == intersection((2, 4), (1, 3))


# ---------------------------------------------------------------------------
# R1 — Intervalo contido em outro (uso de max/min nos extremos)
# ---------------------------------------------------------------------------

def test_r1_contained_interval_uses_inner_bounds():
    # (2,5) contido em (0,10): intersecção (2,5), length 3 -> "YES"
    assert intersection((2, 5), (0, 10)) == "YES"


def test_r1_contained_interval_uses_inner_bounds_composite():
    # (2,6) contido em (0,10): length 4 -> "NO"
    assert intersection((0, 10), (2, 6)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada tratados pelo código (inteiros, comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_returns_string_yes_type():
    result = intersection((0, 3), (0, 3))
    assert isinstance(result, str)
    assert result == "YES"


def test_r1_returns_string_no_type():
    result = intersection((0, 1), (5, 6))
    assert isinstance(result, str)
    assert result == "NO"


def test_r1_large_prime_length_yes():
    # length = 997 (primo)
    assert intersection((0, 997), (-1000, 1000)) == "YES"


def test_r1_large_composite_length_no():
    # length = 1000 (composto)
    assert intersection((0, 1000), (-1000, 1000)) == "NO"
