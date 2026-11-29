import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (input/output samples)
# ---------------------------------------------------------------------------

def test_r1_sample_adjacent_intervals_no_intersection_length_one():
    # Intervalos (1,2) e (2,3): interseção em (2,2), comprimento 0 -> NO
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_sample_negative_intervals_overlap_length_two():
    # (-1,1) e (0,4): interseção (0,1), comprimento 1 -> não primo -> NO
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_sample_negative_range_prime_length_yes():
    # (-3,-1) e (-5,5): interseção (-3,-1), comprimento 2 -> primo -> YES
    assert intersection((-3, -1), (-5, 5)) == "YES"


def test_r1_docstring_example_length_one_not_prime():
    # Exemplo da docstring: (1,3) e (2,4) -> interseção (2,3), comprimento 1 -> NO
    assert intersection((1, 3), (2, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Ramo "length > 0 and is_prime(length)" -> YES
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("length", [2, 3, 5, 7, 11, 13, 17, 19, 23])
def test_r1_prime_length_returns_yes(length):
    # Intervalos idênticos de comprimento primo -> YES
    assert intersection((0, length), (0, length)) == "YES"


def test_r1_prime_length_yes_with_offset_intervals():
    # (0,5) e (3,10): interseção (3,5), comprimento 2 -> YES
    assert intersection((0, 5), (3, 10)) == "YES"


def test_r1_prime_length_yes_all_negative_values():
    # (-10,-5) e (-8,-2): interseção (-8,-5), comprimento 3 -> YES
    assert intersection((-10, -5), (-8, -2)) == "YES"


# ---------------------------------------------------------------------------
# R1 - Ramo "length > 0 and is_prime(length)" -> NO por não primo
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("length", [4, 6, 8, 9, 10, 12, 15, 16, 20, 25])
def test_r1_composite_length_returns_no(length):
    assert intersection((0, length), (0, length)) == "NO"


def test_r1_length_one_is_not_prime_returns_no():
    # Comprimento 1: is_prime retorna False (num == 1)
    assert intersection((0, 1), (0, 1)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Ramo "length > 0" falso: intervalos sem interseção de comprimento positivo
# ---------------------------------------------------------------------------

def test_r1_disjoint_intervals_return_no():
    # (1,2) e (5,6): l=5, r=2, length=-3 -> NO
    assert intersection((1, 2), (5, 6)) == "NO"


def test_r1_disjoint_intervals_reversed_order_return_no():
    assert intersection((5, 6), (1, 2)) == "NO"


def test_r1_touching_intervals_zero_length_return_no():
    # Ponto de contato: (1,2) e (2,3) -> length = 0 -> NO
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_touching_intervals_reversed_zero_length_return_no():
    assert intersection((2, 3), (1, 2)) == "NO"


def test_r1_one_unit_gap_return_no():
    # (1,2) e (3,4): length = 2 - 3 = -1 -> NO
    assert intersection((1, 2), (3, 4)) == "NO"


def test_r1_identical_single_point_intervals_return_no():
    # (3,3) e (3,3): length = 0 -> NO
    assert intersection((3, 3), (3, 3)) == "NO"


def test_r1_point_inside_interval_return_no():
    # (2,2) dentro de (1,5): length = 0 -> NO
    assert intersection((2, 2), (1, 5)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Limites da função is_prime (num == 0, num == 1, num == 2)
# O comprimento só chega a is_prime quando > 0, então testamos 1 e 2 via
# intervalos; 0 é coberto pelo ramo de comprimento não positivo.
# ---------------------------------------------------------------------------

def test_r1_boundary_length_two_is_prime_yes():
    # Menor primo: num == 2 -> True
    assert intersection((0, 2), (0, 10)) == "YES"


def test_r1_boundary_length_three_is_prime_yes():
    # Primeiro primo ímpar: laço range(2, 3) não encontra divisor -> True
    assert intersection((0, 3), (0, 3)) == "YES"


def test_r1_boundary_length_four_first_composite_with_divisor_no():
    # Primeiro composto com divisor 2 no laço -> False
    assert intersection((0, 4), (0, 4)) == "NO"


def test_r1_boundary_square_of_prime_no():
    # 49 = 7*7: divisor 7 encontrado no laço -> False
    assert intersection((0, 49), (0, 49)) == "NO"


def test_r1_boundary_large_prime_yes():
    # 97 é primo -> YES
    assert intersection((0, 97), (0, 97)) == "YES"


# ---------------------------------------------------------------------------
# R1 - Uso de max/min nos limites (ordem de argumentos)
# ---------------------------------------------------------------------------

def test_r1_argument_order_does_not_change_result_yes():
    assert intersection((0, 5), (3, 10)) == intersection((3, 10), (0, 5)) == "YES"


def test_r1_argument_order_does_not_change_result_no():
    assert intersection((-1, 1), (0, 4)) == intersection((0, 4), (-1, 1)) == "NO"


def test_r1_one_interval_contains_other_yes():
    # (0,10) contém (2,5): interseção (2,5), comprimento 3 -> YES
    assert intersection((0, 10), (2, 5)) == "YES"


def test_r1_one_interval_contains_other_reversed_yes():
    assert intersection((2, 5), (0, 10)) == "YES"


def test_r1_one_interval_contains_other_composite_no():
    # (0,10) contém (1,5): interseção (1,5), comprimento 4 -> NO
    assert intersection((0, 10), (1, 5)) == "NO"


def test_r1_identical_intervals_prime_length_yes():
    assert intersection((-3, 2), (-3, 2)) == "YES"


def test_r1_identical_intervals_composite_length_no():
    assert intersection((-2, 2), (-2, 2)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Valores limite de comprimento: fronteira entre positivo e não positivo
# ---------------------------------------------------------------------------

def test_r1_boundary_length_exactly_zero_return_no():
    assert intersection((0, 5), (5, 10)) == "NO"


def test_r1_boundary_length_exactly_one_return_no():
    assert intersection((0, 5), (4, 10)) == "NO"


def test_r1_boundary_length_exactly_two_return_yes():
    assert intersection((0, 5), (3, 10)) == "YES"


# ---------------------------------------------------------------------------
# Entradas com tipos/valores atípicos tratados pelo código atual
# ---------------------------------------------------------------------------

def test_r1_large_negative_coordinates_prime_length_yes():
    assert intersection((-1000, -990), (-995, -980)) == "YES"  # comp. 5


def test_r1_large_coordinates_composite_length_no():
    assert intersection((1000, 1020), (1000, 1020)) == "NO"  # comp. 20


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import intersection




def test_r1_length_two_negative_coordinates_yes():
    # Comprimento 2 com coordenadas negativas
    assert intersection((-5, -3), (-10, -2)) == "YES"


def test_r1_length_two_crossing_zero_yes():
    # Interseção (-1, 1), comprimento 2 -> YES
    assert intersection((-3, 1), (-1, 5)) == "YES"


def test_r1_length_two_identical_intervals_yes():
    assert intersection((7, 9), (7, 9)) == "YES"


def test_r1_length_two_reversed_argument_order_yes():
    assert intersection((10, 20), (8, 12)) == "YES"


def test_r1_length_two_exact_containment_yes():
    # (0, 2) contido em (-5, 5): interseção (0, 2), comprimento 2 -> YES
    assert intersection((0, 2), (-5, 5)) == "YES"


def test_r1_length_three_not_confused_with_two_no_boundary():
    # Comprimento 3 é primo -> YES; garante que o atalho de 2 não altera 3
    assert intersection((0, 3), (-10, 10)) == "YES"


def test_r1_length_two_vs_length_three_distinguished():
    assert intersection((0, 2), (0, 2)) == "YES"
    assert intersection((0, 3), (0, 3)) == "YES"
    assert intersection((0, 1), (0, 1)) == "NO"


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import intersection


def test_r1_length_two_positive_coordinates_yes_corrected():
    # Interseção (2, 4), comprimento 2 -> primo -> YES
    assert intersection((1, 4), (2, 10)) == "YES"


def test_r1_length_one_from_docstring_style_no_corrected():
    # Interseção (2, 3), comprimento 1 -> não primo -> NO
    assert intersection((1, 3), (2, 10)) == "NO"


def test_r1_length_zero_touching_at_point_no_corrected():
    # Interseção degenerada (5, 5), comprimento 0 -> NO
    assert intersection((0, 5), (5, 9)) == "NO"


def test_r1_negative_intersection_length_no_corrected():
    # Intervalos disjuntos com r < l -> comprimento negativo -> NO
    assert intersection((10, 12), (0, 3)) == "NO"


def test_r1_length_two_at_zero_crossing_yes_corrected():
    # Interseção (0, 2), comprimento 2 -> YES
    assert intersection((-4, 2), (0, 8)) == "YES"


def test_r1_length_three_after_length_two_yes_corrected():
    # Interseção (4, 7), comprimento 3 -> YES
    assert intersection((0, 7), (4, 20)) == "YES"
