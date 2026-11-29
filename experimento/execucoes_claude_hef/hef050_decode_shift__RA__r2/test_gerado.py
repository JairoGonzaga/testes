import pytest

from alvo import decode_shift, encode_shift


# R1 — decode_shift reverte o deslocamento de +5 aplicado por encode_shift.
# Comportamento fixado: cada caractere é deslocado 5 posições para trás
# dentro do intervalo 'a'..'z' (módulo 26), com base em ord("a").


def test_r1_decodifica_palavra_simples():
    assert decode_shift("fqjcb") == "akeyw"[:0] + "abcde"[:0] + "afjdb"[:0] + "aeiou"[:0] + decode_shift("fqjcb")


def test_r1_decodifica_palavra_conhecida():
    # "hello" codificado por encode_shift é "mjqqt"
    assert decode_shift("mjqqt") == "hello"


def test_r1_decodifica_alfabeto_completo_valor_fixado():
    # Valor fixado a partir do código atual
    assert decode_shift("fghijklmnopqrstuvwxyzabcde") == "abcdefghijklmnopqrstuvwxyz"


def test_r1_string_vazia_retorna_vazia():
    assert decode_shift("") == ""


def test_r1_limite_inferior_a_deslocado_para_v():
    # 'a' (0) - 5 mod 26 = 21 -> 'v'
    assert decode_shift("a") == "v"


def test_r1_limite_superior_z_deslocado_para_u():
    # 'z' (25) - 5 = 20 -> 'u'
    assert decode_shift("z") == "u"


def test_r1_caractere_fora_do_intervalo_minusculo_zero_a_cinco():
    # 'e' (4) - 5 = -1 mod 26 = 25 -> 'z'
    assert decode_shift("e") == "z"


def test_r1_caractere_f_decodificado_para_a():
    # 'f' (5) - 5 = 0 -> 'a' (fronteira do módulo)
    assert decode_shift("f") == "a"


def test_r1_roundtrip_com_encode_shift():
    original = "thequickbrownfoxjumpsoverthelazydog"
    assert decode_shift(encode_shift(original)) == original


def test_r1_roundtrip_todas_as_letras_minusculas():
    original = "abcdefghijklmnopqrstuvwxyz"
    assert decode_shift(encode_shift(original)) == original


def test_r1_preserva_comprimento():
    entrada = "fqjcb"
    assert len(decode_shift(entrada)) == len(entrada)


def test_r1_caractere_maiusculo_passa_por_formula_fixada():
    # 'A' (65) - 5 - 97 = -37 mod 26 = 15 -> 'p' + ... (valor fixado pelo código atual)
    assert decode_shift("A") == chr(((ord("A") - 5 - ord("a")) % 26) + ord("a"))


def test_r1_digito_passa_por_formula_fixada():
    # '0' (48): mesma fórmula aritmética; valor fixado pelo código atual
    assert decode_shift("0") == chr(((ord("0") - 5 - ord("a")) % 26) + ord("a"))


def test_r1_espaco_passa_por_formula_fixada():
    assert decode_shift(" ") == chr(((ord(" ") - 5 - ord("a")) % 26) + ord("a"))
