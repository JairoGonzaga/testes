import pytest
from alvo import reverse_delete


# R1 — Remove de s todos os caracteres presentes em c, e verifica se o
# resultado é palíndromo. Retorna tupla (resultado, bool).


def test_r1_exemplo_abcde_ae_nao_palindromo():
    # Exemplo da docstring: remove 'a' e 'e' de "abcde" -> "bcd" (não palíndromo)
    assert reverse_delete("abcde", "ae") == ("bcd", False)


def test_r1_exemplo_abcdef_b_nao_palindromo():
    # Exemplo da docstring: remove 'b' de "abcdef" -> "acdef" (não palíndromo)
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_exemplo_abcdedcba_ab_palindromo():
    # Exemplo da docstring: remove 'a' e 'b' de "abcdedcba" -> "cdedc" (palíndromo)
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


def test_r1_retorno_e_tupla():
    resultado = reverse_delete("abcde", "ae")
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert isinstance(resultado[0], str)
    assert isinstance(resultado[1], bool)


def test_r1_remove_todas_as_ocorrencias_do_caractere():
    # Todas as ocorrências de 'a' devem ser removidas, não apenas a primeira
    assert reverse_delete("banana", "a") == ("bnn", True)


def test_r1_caractere_de_c_ausente_em_s_mantem_s():
    # Nenhum caractere de c aparece em s: resultado é s inalterado
    assert reverse_delete("abc", "xyz") == ("abc", False)


def test_r1_c_vazio_nao_remove_nada():
    # c sem caracteres: nenhum caractere de s deve ser removido
    assert reverse_delete("abcba", "") == ("abcba", True)


def test_r1_s_vazio_resulta_em_string_vazia_palindromo():
    # s vazio: resultado vazio, que lê-se igual de trás para frente
    assert reverse_delete("", "abc") == ("", True)


def test_r1_s_e_c_vazios():
    assert reverse_delete("", "") == ("", True)


def test_r1_todos_os_caracteres_removidos_resulta_em_vazio_palindromo():
    # Todos os caracteres de s estão em c: resultado vazio
    assert reverse_delete("aaa", "a") == ("", True)


def test_r1_resultado_um_unico_caractere_e_palindromo():
    # Após a remoção sobra um único caractere: palíndromo
    assert reverse_delete("abc", "ab") == ("c", True)


def test_r1_resultado_dois_caracteres_iguais_e_palindromo():
    assert reverse_delete("xaax", "a") == ("xx", True)


def test_r1_resultado_dois_caracteres_diferentes_nao_e_palindromo():
    assert reverse_delete("xaby", "a") == ("xby", False)


def test_r1_diferenca_maiusculas_minusculas_e_respeitada():
    # Caracteres são comparados como são: 'A' não remove 'a'
    assert reverse_delete("aAa", "A") == ("aa", True)


def test_r1_caractere_repetido_em_c_nao_altera_resultado():
    # Repetir caracteres em c não muda a remoção
    assert reverse_delete("abcde", "aaee") == ("bcd", False)


def test_r1_palindromo_com_comprimento_par():
    # "abba" é palíndromo; remover 'c' de "abccba" -> "abba"
    assert reverse_delete("abccba", "c") == ("abba", True)


def test_r1_palindromo_com_comprimento_impar():
    assert reverse_delete("abcdcba", "x") == ("abcdcba", True)


def test_r1_nao_palindromo_quando_resultado_difere_do_reverso():
    assert reverse_delete("abcdef", "") == ("abcdef", False)
