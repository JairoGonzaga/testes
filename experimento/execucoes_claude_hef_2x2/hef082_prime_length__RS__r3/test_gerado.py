import pytest
from alvo import prime_length


# R1: retorna True se o comprimento da string for primo, False caso contrário.

# --- Caminho: l == 0 (if l == 0 or l == 1 -> True no primeiro operando) ---
def test_r1_empty_string_returns_false():
    assert prime_length("") is False


# --- Caminho: l == 1 (if l == 0 or l == 1 -> True no segundo operando) ---
def test_r1_length_one_returns_false():
    assert prime_length("a") is False


# --- Limite: l == 2 (menor primo; laço range(2, 2) não executa) ---
def test_r1_length_two_is_prime_returns_true():
    assert prime_length("ab") is True


# --- Limite: l == 3 (primo ímpar; laço range(2, 3) executa, 3 % 2 != 0) ---
def test_r1_length_three_is_prime_returns_true():
    assert prime_length("abc") is True


# --- Caminho: l composto divisível pelo primeiro divisor (l == 4, 4 % 2 == 0) ---
def test_r1_length_four_composite_returns_false():
    assert prime_length("abcd") is False


# --- Limite: l == 5 (primo; laço percorre 2, 3, 4 sem divisor) ---
def test_r1_length_five_is_prime_returns_true():
    assert prime_length("abcde") is True


# --- Caminho: composto com divisor em posição intermediária (l == 9 = 3*3) ---
def test_r1_length_nine_composite_returns_false():
    assert prime_length("a" * 9) is False


# --- Caminho: composto cujo menor divisor é o próprio quadrado (l == 25 = 5*5) ---
def test_r1_length_twentyfive_composite_returns_false():
    assert prime_length("a" * 25) is False


# --- Caminho: primo grande, percorre todo o laço sem divisor (l == 7) ---
def test_r1_length_seven_is_prime_returns_true():
    assert prime_length("a" * 7) is True


# --- Limite: composto par maior que 2 (l == 6, divisível por 2 antes de 3) ---
def test_r1_length_six_composite_returns_false():
    assert prime_length("a" * 6) is False


# --- Exemplos da docstring (R1) ---
def test_r1_docstring_example_hello_returns_true():
    assert prime_length("Hello") is True


def test_r1_docstring_example_abcdcba_returns_true():
    assert prime_length("abcdcba") is True


def test_r1_docstring_example_kittens_returns_true():
    assert prime_length("kittens") is True


def test_r1_docstring_example_orange_returns_false():
    assert prime_length("orange") is False


# --- Tipo de retorno: sempre bool (True/False literais) ---
@pytest.mark.parametrize("texto", ["", "a", "ab", "abc", "abcd", "abcde"])
def test_r1_return_type_is_bool(texto):
    assert isinstance(prime_length(texto), bool)


# --- Varredura de comprimentos 0 a 30 contra a lista de primos conhecida ---
PRIMOS_ATE_30 = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29}


@pytest.mark.parametrize("comprimento", range(0, 31))
def test_r1_all_lengths_up_to_30_match_primality(comprimento):
    resultado = prime_length("a" * comprimento)
    esperado = comprimento in PRIMOS_ATE_30
    assert resultado is esperado
