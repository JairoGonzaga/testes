import pytest
from alvo import decode_shift, encode_shift


# R1 — decode_shift recebe uma string codificada por encode_shift e retorna a string decodificada.

def test_r1_decodifica_palavra_simples():
    # Verifica que decode_shift inverte encode_shift para uma palavra simples.
    assert decode_shift(encode_shift("hello")) == "hello"


def test_r1_decodifica_string_conhecida():
    # Verifica decodificação de um valor conhecido: "fghij" foi gerado a partir de "abcde".
    assert decode_shift("fghij") == "abcde"


def test_r1_decodifica_todas_as_letras_do_alfabeto():
    # Verifica que todo o alfabeto minúsculo é revertido corretamente.
    original = "abcdefghijklmnopqrstuvwxyz"
    assert decode_shift(encode_shift(original)) == original


def test_r1_fronteira_letra_a_wraparound():
    # Verifica o limite de volta ao início do alfabeto: 'a' codificado é 'f' e deve voltar a 'a'.
    assert decode_shift("f") == "a"


def test_r1_fronteira_letra_z_wraparound():
    # Verifica o limite do fim do alfabeto: 'z' codificado é 'e' e deve voltar a 'z'.
    assert decode_shift("e") == "z"


def test_r1_string_vazia():
    # Verifica que uma string vazia retorna uma string vazia.
    assert decode_shift("") == ""


def test_r1_roundtrip_string_longa():
    # Verifica a propriedade de inversão para uma string mais longa.
    original = "thequickbrownfoxjumpsoverthelazydog"
    assert decode_shift(encode_shift(original)) == original
