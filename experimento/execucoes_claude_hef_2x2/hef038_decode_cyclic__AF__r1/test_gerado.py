import pytest

from alvo import decode_cyclic, encode_cyclic


# R1 — decode_cyclic recebe uma string codificada por encode_cyclic e retorna a string decodificada.

def test_r1_roundtrip_palavra_simples():
    original = "hello"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_multiplos_de_tres():
    original = "abcdef"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_tamanho_nao_multiplo_de_tres():
    original = "abcdefgh"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_um_caractere_fronteira():
    original = "a"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_dois_caracteres_fronteira():
    original = "ab"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_tres_caracteres_fronteira():
    original = "abc"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_string_vazia_fronteira():
    assert decode_cyclic(encode_cyclic("")) == ""


def test_r1_decodifica_exemplo_conhecido_grupo_de_tres():
    # encode_cyclic("abc") == "bca"; decodificar deve voltar para "abc".
    assert decode_cyclic("bca") == "abc"


def test_r1_decodifica_grupo_incompleto_inalterado():
    # Grupos com menos de 3 caracteres não são rotacionados na codificação,
    # portanto a decodificação deve mantê-los iguais.
    assert decode_cyclic(encode_cyclic("ab")) == "ab"


def test_r1_decodifica_multiplos_grupos_com_resto():
    original = "The quick brown fox"
    encoded = encode_cyclic(original)
    assert decode_cyclic(encoded) == original


def test_r1_roundtrip_com_espacos_e_pontuacao():
    original = "a b, c! d?"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_com_caracteres_unicode():
    original = "çãõéíóú ñ"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_string_longa():
    original = "abcdefghijklmnopqrstuvwxyz" * 20
    assert decode_cyclic(encode_cyclic(original)) == original
