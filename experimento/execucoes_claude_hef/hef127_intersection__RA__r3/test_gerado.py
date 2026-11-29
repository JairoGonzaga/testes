import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (samples)
# ---------------------------------------------------------------------------

def test_r1_sample_adjacent_intervals_no_intersection_point_returns_no():
    # (1,2) e (2,3): interseção é o ponto 2, comprimento 0 -> não primo
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_sample_negative_overlap_returns_no():
    # (-1,1) e (0,4): interseção (0,1), comprimento 1 -> não primo
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_sample_negative_intervals_prime_length_returns_yes():
    # (-3,-1) e (-5,5): interseção (-3,-1), comprimento 2 -> primo
    assert intersection((-3, -1), (-5, 5)) == "YES"


def test_r1_docstring_example_length_one_returns_no():
    # (1,3) e (2,4): interseção (2,3), comprimento 1 -> não primo
    assert intersection((1, 3), (2, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Ramo de caminho: comprimento primo -> "YES" (is_prime True)
# ---------------------------------------------------------------------------

def test_r1_prime_length_3_returns_yes():
    # interseção (0,3), comprimento 3 -> primo
    assert intersection((0, 3), (0, 5)) == "YES"


def test_r1_prime_length_5_returns_yes():
    assert intersection((0, 5), (0, 10)) == "YES"


def test_r1_prime_length_7_returns_yes():
    assert intersection((1, 8), (-2, 20)) == "YES"


def test_r1_prime_length_13_returns_yes():
    assert intersection((0, 13), (0, 13)) == "YES"


# ---------------------------------------------------------------------------
# R1 - Ramo de caminho: comprimento não primo -> "NO" (is_prime False)
# ---------------------------------------------------------------------------

def test_r1_composite_length_4_returns_no():
    assert intersection((0, 4), (0, 10)) == "NO"


def test_r1_composite_length_6_returns_no():
    assert intersection((0, 6), (-3, 6)) == "NO"


def test_r1_composite_length_9_returns_no():
    assert intersection((0, 9), (0, 9)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Caso de borda do is_prime: comprimento 1 (retorna False)
# ---------------------------------------------------------------------------

def test_r1_length_one_returns_no():
    assert intersection((0, 1), (0, 5)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Caso de borda do is_prime: comprimento 2 (primo, retorna True)
# ---------------------------------------------------------------------------

def test_r1_length_two_is_prime_returns_yes():
    assert intersection((0, 2), (0, 5)) == "YES"


# ---------------------------------------------------------------------------
# R1 - Caso de borda do is_prime: comprimento 0 (retorna False)
# ---------------------------------------------------------------------------

def test_r1_length_zero_via_touching_endpoints_returns_no():
    # (1,2) e (2,3): comprimento 0
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_length_zero_via_identical_point_intervals_returns_no():
    assert intersection((5, 5), (5, 5)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Intervalos que não se intersectam -> "NO" (length <= 0 curto-circuita)
# ---------------------------------------------------------------------------

def test_r1_disjoint_intervals_first_before_second_returns_no():
    assert intersection((0, 2), (5, 10)) == "NO"


def test_r1_disjoint_intervals_second_before_first_returns_no():
    assert intersection((5, 10), (0, 2)) == "NO"


def test_r1_disjoint_negative_intervals_returns_no():
    assert intersection((-10, -5), (-3, 0)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Comparação de limites: length > 0 (valor exatamente 0 e -1 vs 1)
# ---------------------------------------------------------------------------

def test_r1_boundary_length_minus_one_returns_no():
    # interseção negativa (-1): r - l = -1
    assert intersection((0, 1), (3, 5)) == "NO"


def test_r1_boundary_length_exactly_one_positive_returns_no():
    # length = 1 (menor valor positivo) -> is_prime(1) é False
    assert intersection((0, 1), (0, 1)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Ordem dos argumentos e simetria
# ---------------------------------------------------------------------------

def test_r1_symmetry_swapping_intervals_gives_same_result():
    assert intersection((0, 5), (0, 3)) == intersection((0, 3), (0, 5))


def test_r1_symmetry_swapping_intervals_negative_case():
    assert intersection((-5, 5), (-3, -1)) == intersection((-3, -1), (-5, 5))


# ---------------------------------------------------------------------------
# R1 - Intervalos contidos um no outro (max/min)
# ---------------------------------------------------------------------------

def test_r1_nested_interval_uses_inner_length_prime_returns_yes():
    # (2,7) dentro de (0,10): interseção (2,7), comprimento 5 -> primo
    assert intersection((0, 10), (2, 7)) == "YES"


def test_r1_nested_interval_uses_inner_length_composite_returns_no():
    # (0,8) dentro de (-5,10): interseção (0,8), comprimento 8 -> não primo
    assert intersection((-5, 10), (0, 8)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Valores com números negativos cruzando zero
# ---------------------------------------------------------------------------

def test_r1_negative_crossing_zero_prime_length_returns_yes():
    # interseção (-2, 3), comprimento 5 -> primo
    assert intersection((-2, 3), (-5, 10)) == "YES"


def test_r1_negative_crossing_zero_composite_length_returns_no():
    # interseção (-1, 3), comprimento 4 -> não primo
    assert intersection((-1, 3), (-5, 10)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Entradas grandes (valores-limite do laço do is_prime)
# ---------------------------------------------------------------------------

def test_r1_large_prime_length_returns_yes():
    # comprimento 997 (primo)
    assert intersection((0, 997), (0, 10000)) == "YES"


def test_r1_large_composite_length_returns_no():
    # comprimento 1000 (composto)
    assert intersection((0, 1000), (0, 10000)) == "NO"


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / atípicas (comportamento atual observado)
# ---------------------------------------------------------------------------

def test_r1_start_greater_than_end_in_interval_is_not_validated():
    # Não há validação: interval1 = (5, 0) gera max(5,x)/min(0,y) e length negativo -> "NO"
    assert intersection((5, 0), (0, 10)) == "NO"


def test_r1_float_inputs_with_prime_length_returns_yes():
    # Código não valida tipos; 0.0..3.0 -> length 3.0, is_prime(3.0) usa range(2, 3.0) -> TypeError
    # Mantemos o comportamento de inteiros apenas; floats não são suportados
    with pytest.raises(TypeError):
        intersection((0.0, 3.0), (0.0, 5.0))
