import pytest
from alvo import reverse_delete


# R1 — Remove de s todos os caracteres presentes em c e retorna (resultado, é_palíndromo)

# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_docstring_abcde_ae():
    assert reverse_delete("abcde", "ae") == ("bcd", False)


def test_r1_exemplo_docstring_abcdef_b():
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_exemplo_docstring_abcdedcba_ab():
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


# --- Caminho: laço de filtragem com caracteres que existem em c ---

def test_r1_remove_um_unico_caractere_do_inicio():
    assert reverse_delete("xabc", "x") == ("abc", False)


def test_r1_remove_caractere_do_fim():
    assert reverse_delete("abcx", "x") == ("abc", False)


def test_r1_remove_todas_ocorrencias_de_um_caractere():
    assert reverse_delete("aabbaa", "a") == ("bb", True)


def test_r1_remove_varias_ocorrencias_de_caracteres_diferentes():
    assert reverse_delete("abababab", "ab") == ("", True)


# --- Caminho: nenhum caractere de s está em c (filtro não remove nada) ---

def test_r1_c_sem_nenhum_caractere_em_comum_mantem_s():
    assert reverse_delete("abc", "xyz") == ("abc", False)


def test_r1_c_sem_caractere_em_comum_com_palindromo_mantem_palindromo():
    assert reverse_delete("racecar", "z") == ("racecar", True)


# --- Valores-limite: strings vazias ---

def test_r1_s_vazio_c_vazio():
    assert reverse_delete("", "") == ("", True)


def test_r1_s_vazio_c_nao_vazio():
    assert reverse_delete("", "abc") == ("", True)


def test_r1_s_nao_vazio_c_vazio_nao_remove_nada():
    assert reverse_delete("abc", "") == ("abc", False)


def test_r1_s_nao_vazio_c_vazio_palindromo():
    assert reverse_delete("aba", "") == ("aba", True)


# --- Valores-limite: tamanho 1 ---

def test_r1_s_um_caractere_removido():
    assert reverse_delete("a", "a") == ("", True)


def test_r1_s_um_caractere_nao_removido():
    assert reverse_delete("a", "b") == ("a", True)


def test_r1_c_um_caractere_igual_ao_de_s():
    assert reverse_delete("b", "b") == ("", True)


# --- Verificação de palíndromo: pares e ímpares ---

def test_r1_resultado_palindromo_tamanho_impar():
    assert reverse_delete("abcba", "z") == ("abcba", True)


def test_r1_resultado_palindromo_tamanho_par():
    assert reverse_delete("abba", "z") == ("abba", True)


def test_r1_resultado_nao_palindromo_tamanho_par():
    assert reverse_delete("abcd", "z") == ("abcd", False)


def test_r1_resultado_nao_palindromo_tamanho_impar():
    assert reverse_delete("abcde", "z") == ("abcde", False)


def test_r1_resultado_palindromo_apos_remocao_que_nao_era_palindromo():
    # "abxba" não é palíndromo; sem 'x' vira "abba", que é.
    assert reverse_delete("abxba", "x") == ("abba", True)


def test_r1_resultado_deixa_de_ser_palindromo_apos_remocao():
    # "aba" é palíndromo; removendo 'b' vira "aa" (ainda palíndromo).
    # Já "abca" removendo 'b' vira "aca" (palíndromo); "abcd" removendo 'd' vira "abc" (não).
    assert reverse_delete("abcd", "d") == ("abc", False)


# --- Sensibilidade a maiúsculas/minúsculas (comportamento atual) ---

def test_r1_diferencia_maiusculas_de_minusculas():
    assert reverse_delete("aA", "a") == ("A", True)


def test_r1_maiuscula_em_c_nao_remove_minuscula_em_s():
    assert reverse_delete("abc", "A") == ("abc", False)


# --- Caracteres especiais, espaços e dígitos ---

def test_r1_remove_espacos_quando_presentes_em_c():
    assert reverse_delete("a b c", " ") == ("abc", False)


def test_r1_remove_digitos():
    assert reverse_delete("a1b2c3", "123") == ("abc", False)


def test_r1_caracteres_unicode_preservados_quando_nao_em_c():
    assert reverse_delete("ação", "x") == ("ação", False)


def test_r1_remove_caractere_unicode_presente_em_c():
    assert reverse_delete("açaí", "ç") == ("aai", True)


# --- Ordem dos caracteres em c é irrelevante ---

def test_r1_ordem_dos_caracteres_em_c_nao_importa():
    assert reverse_delete("abcde", "ea") == reverse_delete("abcde", "ae")


# --- Repetição de caracteres em c não altera o resultado ---

def test_r1_c_com_caracteres_repetidos_equivale_a_c_unico():
    assert reverse_delete("abcde", "aaee") == ("bcd", False)


# --- Tipo de retorno ---

def test_r1_retorno_e_tupla_de_dois_elementos():
    resultado = reverse_delete("abc", "b")
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_segundo_elemento_e_booleano():
    resultado = reverse_delete("abc", "b")
    assert isinstance(resultado[1], bool)


def test_r1_primeiro_elemento_e_string():
    resultado = reverse_delete("abc", "b")
    assert isinstance(resultado[0], str)


# --- Entradas inválidas (comportamento atual do código) ---

def test_r1_s_none_levanta_type_error():
    with pytest.raises(TypeError):
        reverse_delete(None, "a")


def test_r1_c_none_levanta_type_error_quando_s_nao_vazio():
    with pytest.raises(TypeError):
        reverse_delete("abc", None)


def test_r1_s_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        reverse_delete(123, "a")


def test_r1_c_inteiro_levanta_type_error_quando_s_nao_vazio():
    with pytest.raises(TypeError):
        reverse_delete("abc", 1)


def test_r1_s_lista_de_caracteres_retorna_string_resultante():
    # Iterável de caracteres é aceito: a comprehension itera sobre ele.
    assert reverse_delete(["a", "b", "c"], "b") == ("ac", False)
