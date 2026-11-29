import pytest
from alvo import is_happy


# ---------------------------------------------------------------------------
# R1 — String é "happy" se len >= 3 e todo trio de letras consecutivas é distinto
# ---------------------------------------------------------------------------

# --- Caminho: len(s) < 3 (return False) ---

def test_r1_len_zero_string_returns_false():
    assert is_happy("") is False


def test_r1_len_one_returns_false():
    assert is_happy("a") is False


def test_r1_len_two_distinct_returns_false():
    # Limite superior do ramo len < 3: comprimento 2 nunca é happy, mesmo sem repetição
    assert is_happy("ab") is False


def test_r1_len_two_equal_returns_false():
    assert is_happy("aa") is False


# --- Limite exato: len == 3 (primeiro comprimento que entra no laço) ---

def test_r1_len_three_all_distinct_returns_true():
    assert is_happy("adb") is True


def test_r1_len_three_first_two_equal_returns_false():
    assert is_happy("aab") is False


def test_r1_len_three_last_two_equal_returns_false():
    # Cobre s[i+1] == s[i+2]
    assert is_happy("xyy") is False


def test_r1_len_three_first_and_last_equal_returns_false():
    # Cobre s[i] == s[i+2] (única condição que só exige o trio)
    assert is_happy("aba") is False


def test_r1_len_three_all_equal_returns_false():
    assert is_happy("aaa") is False


# --- Laço com múltiplas janelas: todas válidas (return True no fim) ---

def test_r1_len_four_all_windows_distinct_returns_true():
    assert is_happy("abcd") is True


def test_r1_len_five_all_windows_distinct_returns_true():
    assert is_happy("abcde") is True


def test_r1_len_six_repeating_cycle_of_three_returns_true():
    # Cada janela de 3 é distinta (abc, bca, cab, abc) -> happy
    assert is_happy("abcabc") is True


def test_r1_long_string_no_repeats_in_any_window_returns_true():
    assert is_happy("abcdefghij") is True


# --- Falha em janelas intermediárias / finais (return False dentro do laço) ---

def test_r1_repeat_in_first_window_returns_false():
    assert is_happy("aabcd") is False


def test_r1_repeat_in_middle_window_returns_false():
    # Janelas: abc OK, bcb falha em s[i]==s[i+2]
    assert is_happy("abcbd") is False


def test_r1_repeat_in_last_window_returns_false():
    # Janela final "cdd" falha em s[i+1]==s[i+2]
    assert is_happy("abcdd") is False


def test_r1_aabb_returns_false():
    # Exemplo da docstring
    assert is_happy("aabb") is False


def test_r1_abcd_docstring_example_returns_true():
    # Exemplo da docstring
    assert is_happy("abcd") is True


# --- Verificação de cada uma das três condições isoladamente no laço ---

def test_r1_only_adjacent_first_pair_equal_returns_false():
    # s[i] == s[i+1] verdadeiro, demais condições falsas na janela
    assert is_happy("aab") is False


def test_r1_only_adjacent_second_pair_equal_returns_false():
    # s[i+1] == s[i+2] verdadeiro, demais falsas
    assert is_happy("abb") is False


def test_r1_only_non_adjacent_equal_returns_false():
    # Apenas s[i] == s[i+2] verdadeiro
    assert is_happy("aba") is False


def test_r1_repeat_beyond_window_does_not_matter_returns_true():
    # 'a' se repete a distância 3 (não dentro de uma mesma janela de 3) -> happy
    assert is_happy("abca") is True


# --- Entradas de tipos/caracteres diferentes (comportamento atual de comparação) ---

def test_r1_numeric_characters_distinct_returns_true():
    assert is_happy("123") is True


def test_r1_numeric_characters_repeated_returns_false():
    assert is_happy("1221") is False




def test_r1_whitespace_counts_as_character_returns_false():
    # Espaços entram na comparação: "a a" -> s[0]==s[2]
    assert is_happy("a a") is False


def test_r1_whitespace_distinct_returns_true():
    assert is_happy("a b") is True
