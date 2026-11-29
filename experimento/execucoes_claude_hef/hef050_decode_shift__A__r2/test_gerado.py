import pytest
from alvo import decode_shift, encode_shift


# R1 — decode_shift recebe uma string codificada por encode_shift e retorna a string decodificada.

def test_r1_decodifica_palavra_simples():
    # "hello" codificado com encode_shift deve voltar a "hello"
    assert decode_shift(encode_shift("hello")) == "hello"


def test_r1_decodifica_valor_conhecido():
    # "abcde" codificado vira "fghij"; decodificar deve voltar a "abcde"
    assert decode_shift("fghij") == "abcde"


def test_r1_decodifica_com_wraparound_no_fim_do_alfabeto():
    # "vwxyz" foi codificado a partir de "qrstu" (deslocamento circular)
    assert decode_shift("vwxyz") == "qrstu"


def test_r1_decodifica_fronteira_primeira_letra_a():
    # 'a' codificado vira 'f'; a fronteira inferior do alfabeto deve decodificar corretamente
    assert decode_shift(encode_shift("a")) == "a"


def test_r1_decodifica_fronteira_ultima_letra_z():
    # 'z' é a fronteira superior do alfabeto e deve decodificar corretamente
    assert decode_shift(encode_shift("z")) == "z"


def test_r1_decodifica_string_vazia():
    # Entrada vazia deve produzir saída vazia
    assert decode_shift("") == ""


def test_r1_decodifica_todas_as_letras_do_alfabeto():
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    assert decode_shift(encode_shift(alfabeto)) == alfabeto


def test_r1_decodificacao_e_inversa_da_codificacao_para_varias_entradas():
    # Propriedade: decode(encode(s)) == s para entradas minúsculas variadas
    for s in ["python", "teste", "zzzz", "aaaa", "abcxyz", "qwertyuiop"]:
        assert decode_shift(encode_shift(s)) == s
