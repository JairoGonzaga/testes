import pytest
from alvo import reverse_delete


# ---------------------------------------------------------------------------
# R1 — Remover de s todos os caracteres presentes em c e verificar se o
# resultado é palíndromo. Retorna tupla (resultado, bool).
# ---------------------------------------------------------------------------

# Exemplos da docstring (caminho principal)

def test_r1_exemplo_docstring_abcde_ae():
    assert reverse_delete("abcde", "ae") == ("bcd", False)


def test_r1_exemplo_docstring_abcdef_b():
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_exemplo_docstring_abcdedcba_ab():
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


# Caminho: nenhum caractere removido (c não tem interseção com s)

def test_r1_nenhum_caractere_removido_resultado_palindromo_false():
    assert reverse_delete("abc", "xyz") == ("abc", False)


def test_r1_nenhum_caractere_removido_palindromo_true():
    assert reverse_delete("aba", "xyz") == ("aba", True)


# Caminho: todos os caracteres removidos (resultado vazio)

def test_r1_todos_caracteres_removidos_retorna_string_vazia():
    assert reverse_delete("abc", "abc") == ("", True)


def test_r1_c_maior_que_s_remove_tudo():
    assert reverse_delete("ab", "abcdef") == ("", True)


# Valores-limite: strings vazias

def test_r1_s_vazio_c_vazio():
    assert reverse_delete("", "") == ("", True)


def test_r1_s_vazio_c_nao_vazio():
    assert reverse_delete("", "abc") == ("", True)


def test_r1_s_nao_vazio_c_vazio():
    assert reverse_delete("abc", "") == ("abc", False)


def test_r1_s_nao_vazio_c_vazio_palindromo():
    assert reverse_delete("racecar", "") == ("racecar", True)


# Valores-limite: um único caractere

def test_r1_um_caractere_em_s_nao_removido_e_palindromo():
    assert reverse_delete("a", "b") == ("a", True)


def test_r1_um_caractere_em_s_removido():
    assert reverse_delete("a", "a") == ("", True)


def test_r1_um_caractere_em_c_que_nao_esta_em_s():
    assert reverse_delete("x", "y") == ("x", True)


# Valores-limite: borda da remoção (primeiro e último caractere)

def test_r1_remove_primeiro_caractere():
    assert reverse_delete("abcba", "a") == ("bcb", True)


def test_r1_remove_ultimo_caractere():
    assert reverse_delete("abcdz", "z") == ("abcd", False)


# Caminho: palíndromo após remoção, quando o original não é palíndromo

def test_r1_original_nao_palindromo_resultado_palindromo():
    assert reverse_delete("abxcba", "x") == ("abcba", True)


# Caminho: palíndromo original que deixa de ser palíndromo após remoção



# Sensibilidade a maiúsculas/minúsculas (comparação de caracteres é exata)

def test_r1_case_sensitive_remocao_nao_afeta_maiuscula():
    assert reverse_delete("aAa", "a") == ("A", True)


def test_r1_case_sensitive_maiuscula_em_c_nao_remove_minuscula():
    assert reverse_delete("abcABC", "A") == ("abcBC", False)


# Caracteres repetidos e especiais

def test_r1_remove_todas_ocorrencias_repetidas():
    assert reverse_delete("aaaabbbb", "a") == ("bbbb", True)


def test_r1_caracteres_especiais_e_espacos():
    assert reverse_delete("a b c", " ") == ("abc", False)
    assert reverse_delete("a!b!a", "!") == ("aba", True)




# Entradas inválidas: o código não valida tipos. Tipos não-string fazem a
# iteração/comparação falhar (ex.: None não é iterável), gerando TypeError.

def test_r1_entrada_invalida_s_none_gera_typeerror():
    with pytest.raises(TypeError):
        reverse_delete(None, "a")


def test_r1_entrada_invalida_c_none_gera_typeerror():
    with pytest.raises(TypeError):
        reverse_delete("abc", None)


def test_r1_entrada_invalida_s_inteiro_gera_typeerror():
    with pytest.raises(TypeError):
        reverse_delete(123, "a")
