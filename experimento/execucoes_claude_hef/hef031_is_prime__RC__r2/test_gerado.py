"""Testes de regressão para is_prime.

Fixam o comportamento atual do código em produção. Qualquer alteração que
mude o resultado para estas entradas deve fazer um teste falhar.
"""
import pytest

from alvo import is_prime


# ---------------------------------------------------------------------------
# R1 — Retorna True se o número é primo e False caso contrário (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_6_retorna_false():
    assert is_prime(6) is False


def test_r1_exemplo_docstring_101_retorna_true():
    assert is_prime(101) is True


def test_r1_exemplo_docstring_11_retorna_true():
    assert is_prime(11) is True


def test_r1_exemplo_docstring_13441_retorna_true():
    assert is_prime(13441) is True


def test_r1_exemplo_docstring_61_retorna_true():
    assert is_prime(61) is True


def test_r1_exemplo_docstring_4_retorna_false():
    assert is_prime(4) is False


def test_r1_exemplo_docstring_1_retorna_false():
    assert is_prime(1) is False


# ---------------------------------------------------------------------------
# R1 — Caminho `if n < 2: return False` (valores-limite e inválidos)
# ---------------------------------------------------------------------------

def test_r1_zero_retorna_false():
    assert is_prime(0) is False


def test_r1_negativo_retorna_false():
    assert is_prime(-1) is False


def test_r1_negativo_grande_retorna_false():
    assert is_prime(-101) is False


def test_r1_limite_inferior_n_igual_1_retorna_false():
    # Fronteira: n < 2 com n = 1
    assert is_prime(1) is False


def test_r1_limite_n_igual_2_retorna_true():
    # Fronteira: primeiro valor que passa do `if n < 2`
    assert is_prime(2) is True


def test_r1_n_igual_3_retorna_true():
    # Laço range(2, 2) vazio -> retorna True
    assert is_prime(3) is True


# ---------------------------------------------------------------------------
# R1 — Caminho do laço com divisor encontrado (`return False` dentro do for)
# ---------------------------------------------------------------------------

def test_r1_divisivel_por_2_retorna_false():
    assert is_prime(4) is False


def test_r1_divisivel_por_3_retorna_false():
    assert is_prime(9) is False


def test_r1_divisivel_por_primeiro_divisor_ate_raiz_retorna_false():
    # 25 = 5 * 5, divisor encontrado antes do fim do laço
    assert is_prime(25) is False


def test_r1_composto_par_grande_retorna_false():
    assert is_prime(100) is False


def test_r1_composto_com_fatores_distintos_retorna_false():
    assert is_prime(15) is False


def test_r1_quadrado_de_primo_retorna_false():
    assert is_prime(49) is False


# ---------------------------------------------------------------------------
# R1 — Caminho do laço sem divisor (`return True` ao final)
# ---------------------------------------------------------------------------

def test_r1_primo_pequeno_2_3_5_7_retorna_true():
    for primo in (2, 3, 5, 7):
        assert is_prime(primo) is True, f"esperado True para {primo}"


def test_r1_primos_ate_30_retornam_true():
    primos_ate_30 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    for primo in primos_ate_30:
        assert is_prime(primo) is True, f"esperado True para {primo}"


def test_r1_nao_primos_ate_30_retornam_false():
    nao_primos = [0, 1, 4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22,
                  24, 25, 26, 27, 28, 30]
    for n in nao_primos:
        assert is_prime(n) is False, f"esperado False para {n}"


def test_r1_primo_quadrado_limite_proximo_de_raiz_retorna_true():
    # Fronteira do laço range(2, n - 1): 97 é primo e não tem divisor
    assert is_prime(97) is True


def test_r1_primo_grande_retorna_true():
    assert is_prime(7919) is True


def test_r1_composto_grande_retorna_false():
    # 7917 = 3 * 2639
    assert is_prime(7917) is False


# ---------------------------------------------------------------------------
# R1 — Fronteira superior do laço: range(2, n - 1) não testa n - 1
# ---------------------------------------------------------------------------

def test_r1_fronteira_laço_n_menos_1_nao_e_testado_primo_2_retorna_true():
    # Para n = 2 o laço range(2, 1) é vazio; garante o comportamento de borda
    assert is_prime(2) is True


def test_r1_fronteira_laço_n_4_retorna_false():
    # range(2, 3) = [2]; 4 % 2 == 0 -> False
    assert is_prime(4) is False


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada não inteiros (comportamento atual observado)
# ---------------------------------------------------------------------------

def test_r1_float_inteiro_equivalente_primo_retorna_true():
    # 7.0 < 2 é False; range(2, 6.0) levanta TypeError, então o comportamento
    # real é exceção. Fixamos que float levanta TypeError.
    with pytest.raises(TypeError):
        is_prime(7.0)


def test_r1_float_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        is_prime(2.5)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        is_prime(None)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        is_prime("7")
