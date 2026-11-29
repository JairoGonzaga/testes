import pytest
from alvo import reverse_delete


# R1 — Remover de s todos os caracteres presentes em c e verificar se o resultado é palíndromo.
# Retorna uma tupla (string_resultante, bool).


def test_r1_exemplo_abcde_ae_resultado_bcd_nao_palindromo():
    # Exemplo da docstring: remove 'a' e 'e' de "abcde" -> "bcd" (não é palíndromo)
    assert reverse_delete("abcde", "ae") == ("bcd", False)


def test_r1_exemplo_abcdef_b_resultado_acdef_nao_palindromo():
    # Exemplo da docstring: remove 'b' de "abcdef" -> "acdef" (não é palíndromo)
    assert reverse_delete("abcdef", "b") == ("acdef", False)


def test_r1_exemplo_abcdedcba_ab_resultado_cdedc_palindromo():
    # Exemplo da docstring: remove 'a' e 'b' de "abcdedcba" -> "cdedc" (é palíndromo)
    assert reverse_delete("abcdedcba", "ab") == ("cdedc", True)


def test_r1_retorna_tupla_com_dois_elementos():
    resultado = reverse_delete("abcde", "ae")
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_resultado_e_string_e_flag_e_bool():
    resultado_str, eh_palindromo = reverse_delete("abcdedcba", "ab")
    assert isinstance(resultado_str, str)
    assert isinstance(eh_palindromo, bool)


def test_r1_remove_todos_os_caracteres_de_c_em_s():
    # Nenhum caractere de c deve permanecer no resultado
    resultado, _ = reverse_delete("abcdef", "bd")
    assert "b" not in resultado
    assert "d" not in resultado
    assert resultado == "acef"


def test_r1_remove_todas_as_ocorrencias_do_caractere():
    # Todas as ocorrências de um caractere de c devem ser removidas
    resultado, _ = reverse_delete("abababa", "a")
    assert resultado == "bbb"
    assert resultado == "bbb"


def test_r1_palindromo_verificado_sobre_resultado_nao_sobre_original():
    # "abcba" é palíndromo, mas após remover 'c' vira "abba" (ainda palíndromo);
    # "abca" não é palíndromo, mas após remover 'b' vira "aca" (palíndromo).
    resultado, eh_palindromo = reverse_delete("abca", "b")
    assert resultado == "aca"
    assert eh_palindromo is True


def test_r1_resultado_nao_palindromo_quando_sobra_assimetria():
    resultado, eh_palindromo = reverse_delete("abcdef", "z")
    assert resultado == "abcdef"
    assert eh_palindromo is False


# Valores-limite (fronteiras) derivados de R1


def test_r1_limite_s_vazia_resulta_em_string_vazia_palindromo():
    # String vazia lê-se igual de trás para frente
    assert reverse_delete("", "abc") == ("", True)


def test_r1_limite_c_vazia_nao_remove_nada():
    # Sem caracteres a remover, o resultado é a própria s
    assert reverse_delete("abcde", "") == ("abcde", False)


def test_r1_limite_c_vazia_com_s_palindromo_retorna_true():
    assert reverse_delete("abba", "") == ("abba", True)


def test_r1_limite_todos_os_caracteres_removidos_resulta_vazio_palindromo():
    # Se todos os caracteres de s estão em c, o resultado é vazio (palíndromo)
    assert reverse_delete("aaa", "a") == ("", True)


def test_r1_limite_s_e_c_ambas_vazias():
    assert reverse_delete("", "") == ("", True)


def test_r1_limite_um_unico_caractere_restante_e_palindromo():
    # Um único caractere sempre é palíndromo
    assert reverse_delete("abc", "ab") == ("c", True)


def test_r1_limite_s_com_um_caractere_nao_removido_palindromo():
    assert reverse_delete("x", "y") == ("x", True)


def test_r1_limite_s_com_um_caractere_removido_palindromo():
    assert reverse_delete("x", "x") == ("", True)


def test_r1_limite_c_com_caracteres_repetidos_nao_altera_resultado():
    # Caracteres repetidos em c não devem mudar a remoção
    assert reverse_delete("abcde", "aaee") == ("bcd", False)


def test_r1_limite_caracteres_de_c_ausentes_em_s_nao_alteram_resultado():
    assert reverse_delete("abcde", "xyz") == ("abcde", False)


def test_r1_limite_palindromo_de_comprimento_par_apos_remocao():
    # "aabbaa" -> remove 'c'? não há; use exemplo com remoção: "xaabbaax" remove 'x'
    assert reverse_delete("xaabbaax", "x") == ("aabbaa", True)


def test_r1_limite_diferenca_de_caixa_e_considerada_caractere_distinto():
    # 'A' e 'a' são caracteres distintos: remover apenas 'a' mantém 'A'
    assert reverse_delete("aAa", "a") == ("A", True)


# Entradas inválidas (a regra não define tratamento específico; apenas
# verifica-se que a função não aceita silenciosamente tipos incompatíveis
# sem lançar erro, pois a especificação exige strings.)


def test_r1_entrada_invalida_s_nao_string_levanta_erro():
    with pytest.raises((TypeError, AttributeError)):
        reverse_delete(123, "ab")


def test_r1_entrada_invalida_c_nao_string_levanta_erro():
    with pytest.raises((TypeError, AttributeError)):
        reverse_delete("abc", 123)


def test_r1_entrada_invalida_s_none_levanta_erro():
    with pytest.raises((TypeError, AttributeError)):
        reverse_delete(None, "ab")
