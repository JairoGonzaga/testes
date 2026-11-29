import pytest

from alvo import decode_shift, encode_shift


# R1 — decode_shift reverte o deslocamento de +5 aplicado por encode_shift.
# Fórmula atual: chr(((ord(ch) - 5 - ord("a")) % 26) + ord("a"))




def test_r1_decode_retorna_string_vazia_para_entrada_vazia():
    assert decode_shift("") == ""


def test_r1_decode_um_unico_caractere():
    assert decode_shift("f") == "a"


def test_r1_decode_limite_inferior_a_mapeia_para_v():
    # 'a' - 5 cai no início do ciclo módulo 26 -> 'v'
    assert decode_shift("a") == "v"


def test_r1_decode_limite_superior_z_mapeia_para_u():
    assert decode_shift("z") == "u"


def test_r1_decode_fronteira_do_wrap_around():
    # 'e' - 5 = 'z' (wrap-around para trás no alfabeto)
    assert decode_shift("e") == "z"
    # 'f' - 5 = 'a' (última posição sem wrap)
    assert decode_shift("f") == "a"


def test_r1_decode_todas_as_letras_minusculas():
    entrada = "abcdefghijklmnopqrstuvwxyz"
    esperado = "vwxyzabcdefghijklmnopqrstu"
    assert decode_shift(entrada) == esperado


def test_r1_decode_preserva_comprimento():
    entrada = "fqjcb"
    assert len(decode_shift(entrada)) == len(entrada)


def test_r1_decode_inverte_encode_shift_para_minusculas():
    original = "hello"
    assert decode_shift(encode_shift(original)) == original


def test_r1_decode_inverte_encode_shift_alfabeto_completo():
    original = "abcdefghijklmnopqrstuvwxyz"
    assert decode_shift(encode_shift(original)) == original


def test_r1_decode_caracteres_fora_do_intervalo_minusculo_sao_transformados():
    # Comportamento atual: caracteres não minúsculos também passam pela fórmula
    # (ord - 5 - ord('a')) % 26 + ord('a'), resultando em caracteres deslocados.
    assert decode_shift("A") == chr(((ord("A") - 5 - ord("a")) % 26) + ord("a"))


def test_r1_decode_digito_e_transformado_pela_mesma_formula():
    assert decode_shift("5") == chr(((ord("5") - 5 - ord("a")) % 26) + ord("a"))


def test_r1_decode_espaco_e_transformado_pela_mesma_formula():
    assert decode_shift(" ") == chr(((ord(" ") - 5 - ord("a")) % 26) + ord("a"))


def test_r1_decode_entrada_nao_string_levanta_erro():
    # Comportamento atual: None não é iterável por caractere -> TypeError
    with pytest.raises(TypeError):
        decode_shift(None)


def test_r1_decode_entrada_inteira_levanta_erro():
    with pytest.raises(TypeError):
        decode_shift(123)
