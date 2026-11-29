import pytest
from alvo import reverse_delete


# R1 — Remove de s todos os caracteres presentes em c, e verifica se o
# resultado é palíndromo. Retorna tupla (resultado, bool).

def test_r1_exemplo_abcde_ae_resultado_nao_palindromo():
    # Exemplo da docstring: remover 'a' e 'e' de "abcde" gera "bcd" (não palíndromo)
    assert reverse_delete("abcde", "ae") == ("bcd", False)


def test_r1_exemplo_abcdef_b_resultado_nao_palindromo():
    # Exemplo da docstring: remover 'b' de "abcdef" gera "acdef" (não palíndromo)
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_exemplo_abcdedcba_ab_resultado_palindromo():
    # Exemplo da docstring: remover 'a' e 'b' de "abcdedcba" gera "cdedc" (palíndromo)
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


def test_r1_tupla_com_resultado_e_booleano():
    resultado = reverse_delete("abcde", "ae")
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert isinstance(resultado[0], str)
    assert isinstance(resultado[1], bool)


def test_r1_remove_todas_as_ocorrencias_do_caractere():
    # Todas as ocorrências de cada caractere de c devem ser removidas
    assert reverse_delete("aaabbbaaa", "a") == ("bbb", True)


def test_r1_remocao_preserva_ordem_dos_caracteres_restantes():
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_palindromo_verificado_apos_remocao_e_nao_antes():
    # "abcba" não é palíndromo? Na verdade é; usamos caso em que a original
    # não é palíndromo mas o resultado após remoção é.
    # "xaby" não é palíndromo; removendo 'a' e 'b' resta "xy" (não palíndromo).
    # Usando "xaaay" com c="a" -> "xy" não é palíndromo.
    # Caso correto: "abcxcba" com c="x" -> "abccba" é palíndromo.
    assert reverse_delete("abcxcba", "x") == ("abccba", True)


# R1 — Valores-limite (fronteiras)

def test_r1_limite_s_vazia_retorna_palindromo():
    # String vazia é palíndromo (lê-se igual de trás pra frente)
    assert reverse_delete("", "abc") == ("", True)


def test_r1_limite_c_vazia_nao_remove_nada():
    # Sem caracteres a remover, o resultado é a própria s
    assert reverse_delete("abcde", "") == ("abcde", False)


def test_r1_limite_c_vazia_com_s_palindromo():
    assert reverse_delete("abba", "") == ("abba", True)


def test_r1_limite_ambas_vazias():
    assert reverse_delete("", "") == ("", True)


def test_r1_limite_remove_todos_os_caracteres_resulta_em_vazio():
    # Remover todos os caracteres de s deixa string vazia, que é palíndromo
    assert reverse_delete("abc", "abc") == ("", True)


def test_r1_limite_um_unico_caractere_restante_e_palindromo():
    # Um caractere sozinho é palíndromo
    assert reverse_delete("abcd", "abc") == ("d", True)


def test_r1_limite_c_com_caractere_ausente_em_s():
    # Caracteres de c que não aparecem em s não alteram o resultado
    assert reverse_delete("abcde", "xyz") == ("abcde", False)


def test_r1_limite_s_de_um_caractere_nao_removido():
    assert reverse_delete("a", "b") == ("a", True)


def test_r1_limite_s_de_um_caractere_removido():
    assert reverse_delete("a", "a") == ("", True)


def test_r1_limite_palindromo_com_caracteres_repetidos_em_c():
    # c com caracteres repetidos não altera a remoção
    assert reverse_delete("abcdedcba", "aabb") == ("cdedc", True)


def test_r1_sensibilidade_a_maiusculas_minusculas():
    # Comparação de caracteres é exata: 'A' não é removido por 'a'
    assert reverse_delete("Aa", "a") == ("A", True)
    assert reverse_delete("Aba", "a") == ("Ab", False)
