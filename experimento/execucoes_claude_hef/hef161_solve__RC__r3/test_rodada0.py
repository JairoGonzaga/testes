import pytest
from alvo import solve


# ---------- R1: letras invertem caixa; não-letras são mantidas ----------

def test_r1_example_digits_only_reversed():
    # Sem letras -> a string inteira é invertida (caminho R2, ver abaixo)
    assert solve("1234") == "4321"


def test_r1_example_all_lowercase_swapped():
    assert solve("ab") == "AB"


def test_r1_example_mixed_symbols_and_letters():
    assert solve("#a@C") == "#A@c"


def test_r1_single_lowercase_letter():
    assert solve("a") == "A"


def test_r1_single_uppercase_letter():
    assert solve("Z") == "z"


def test_r1_all_uppercase_becomes_lowercase():
    assert solve("ABC") == "abc"


def test_r1_mixed_case_letters_swapped():
    assert solve("aBcD") == "AbCd"


def test_r1_non_letters_kept_in_place_among_letters():
    assert solve("a1b2c3") == "A1B2C3"


def test_r1_spaces_preserved_with_letters():
    assert solve("a b c") == "A B C"


def test_r1_punctuation_preserved_with_letters():
    assert solve("hi!") == "HI!"


def test_r1_letters_at_both_ends_with_non_letters_inside():
    assert solve("x-y") == "X-Y"


def test_r1_unicode_letter_swapcase():
    # isalpha/swapcase também tratam letras não ASCII
    assert solve("é") == "É"


def test_r1_unicode_uppercase_letter_swapcase():
    assert solve("É") == "é"


# ---------- R2: sem letras -> inverter a string ----------

def test_r2_digits_only_reversed():
    assert solve("12345") == "54321"


def test_r2_symbols_only_reversed():
    assert solve("#@!") == "!@#"


def test_r2_mixed_digits_and_symbols_reversed():
    assert solve("1#2@3") == "3@2#1"


def test_r2_single_non_letter_unchanged_after_reverse():
    assert solve("7") == "7"


def test_r2_space_only_reversed_is_same():
    assert solve("   ") == "   "


def test_r2_palindrome_without_letters_unchanged():
    assert solve("121") == "121"


# ---------- Valores-limite da string vazia ----------

def test_r2_empty_string_returns_empty():
    # Sem letras (flg == 0) e len(s) == 0 -> s[0::-1] == ""
    assert solve("") == ""


def test_r2_empty_string_type_is_str():
    assert isinstance(solve(""), str)


# ---------- Limites do if i.isalpha() (letra vs. não letra) ----------

def test_r1_digit_boundary_not_letter():
    # '0' e '9' não são letras: sem letras -> reverte
    assert solve("09") == "90"


def test_r1_char_just_before_a_not_letter():
    # '@' (0x40) vizinho de 'A' (0x41): não letra
    assert solve("@") == "@"


def test_r1_char_just_after_z_not_letter():
    # '[' (0x5B) vizinho de 'Z' (0x5A): não letra
    assert solve("[") == "["


def test_r1_char_just_before_lower_a_not_letter():
    # '`' (0x60) vizinho de 'a' (0x61)
    assert solve("`") == "`"


def test_r1_char_just_after_lower_z_not_letter():
    # '{' (0x7B) vizinho de 'z' (0x7A)
    assert solve("{") == "{"


def test_r1_letter_boundary_A_and_Z_swapped():
    assert solve("AZ") == "az"


def test_r1_letter_boundary_a_and_z_swapped():
    assert solve("az") == "AZ"


# ---------- Caminho de flg: transição de flg=0 para flg=1 ----------

def test_flg_letter_at_end_switches_to_swapcase_path():
    # Sem reversão: a última posição é letra
    assert solve("12a") == "12A"


def test_flg_letter_at_start_no_reversal():
    assert solve("a12") == "A12"


def test_flg_only_one_letter_among_many_non_letters_no_reversal():
    assert solve("1#a$2") == "1#A$2"


# ---------- Integridade do comprimento e da ordem ----------

def test_length_preserved_with_letters():
    s = "Hello, World! 123"
    assert len(solve(s)) == len(s)


def test_length_preserved_without_letters():
    s = "12345#@"
    assert len(solve(s)) == len(s)


def test_non_letter_positions_preserved_with_letters():
    s = "a1B2c"
    out = solve(s)
    for i, ch in enumerate(s):
        if not ch.isalpha():
            assert out[i] == ch


def test_letter_positions_have_swapped_case():
    s = "a1B2c"
    out = solve(s)
    for i, ch in enumerate(s):
        if ch.isalpha():
            assert out[i] == ch.swapcase()


# ---------- Entradas inválidas ----------

def test_invalid_none_raises_type_error():
    # list(None) levanta TypeError
    with pytest.raises(TypeError):
        solve(None)


def test_invalid_int_raises_type_error():
    # list(123) levanta TypeError
    with pytest.raises(TypeError):
        solve(123)


