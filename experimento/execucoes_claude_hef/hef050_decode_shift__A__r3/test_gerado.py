import pytest

from alvo import decode_shift, encode_shift


# R1 — decode_shift recebe uma string codificada por encode_shift e retorna a string decodificada.
# Relação implícita nas regras: decode_shift(encode_shift(s)) == s para entradas no domínio de encode_shift
# (letras minúsculas a-z). A inversa é deslocar cada caractere 5 posições para trás no alfabeto.


def test_r1_decodifica_string_simples():
    # "f" codificado é "k"; decodificar "k" deve retornar "f"
    assert decode_shift("k") == "f"


def test_r1_decodifica_palavra_completa():
    # Ida-e-volta com encode_shift: a decodificação deve restaurar o original
    original = "hello"
    assert decode_shift(encode_shift(original)) == original


def test_r1_decodifica_saida_de_encode_shift_conhecida():
    # encode_shift("hello") == "mjqqt"; decodificar deve retornar "hello"
    assert decode_shift("mjqqt") == "hello"


def test_r1_decodifica_string_vazia():
    # Entrada vazia: nenhum caractere a decodificar
    assert decode_shift("") == ""


def test_r1_decodifica_todas_as_letras_do_alfabeto():
    # Verifica o alfabeto inteiro: decodificar encode_shift de cada letra restaura a letra
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    assert decode_shift(encode_shift(alfabeto)) == alfabeto


def test_r1_fronteira_wrap_around_inicio_do_alfabeto():
    # Fronteira: 'a' codificado vira 'f'; 'e' codificado vira 'j'.
    # Decodificar 'a' deve dar 'v' (wrap-around para trás a partir de 'a')
    assert decode_shift("a") == "v"


def test_r1_fronteira_wrap_around_fim_do_alfabeto():
    # Fronteira: 'z' decodificado deve dar 'u'
    assert decode_shift("z") == "u"


def test_r1_ida_e_volta_com_todas_as_letras_individualmente():
    # Cada letra isolada deve sobreviver ao ciclo encode -> decode
    for ch in "abcdefghijklmnopqrstuvwxyz":
        assert decode_shift(encode_shift(ch)) == ch


def test_r1_ida_e_volta_com_palavra_longa():
    original = "thequickbrownfoxjumpsoverthelazydog"
    assert decode_shift(encode_shift(original)) == original
