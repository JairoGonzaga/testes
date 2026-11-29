"""Testes de regressão para decode_cyclic (HumanEvalFix Python/38).

Os valores esperados foram derivados do comportamento atual do código em produção.
"""
import pytest

from alvo import decode_cyclic, encode_cyclic


# R1 — decode_cyclic recebe uma string codificada por encode_cyclic e devolve a original.

def test_r1_decode_string_vazia():
    # Caminho: lista de grupos vazia (len(s) == 0)
    assert decode_cyclic("") == ""


def test_r1_decode_um_caractere():
    # Limite: grupo com 1 elemento (não é rotacionado)
    assert decode_cyclic("a") == "a"


def test_r1_decode_dois_caracteres():
    # Limite: grupo com 2 elementos (não é rotacionado)
    assert decode_cyclic("ab") == "ab"


def test_r1_decode_tres_caracteres():
    # Limite: exatamente um grupo completo de 3 elementos
    # encode("abc") == "bca"; decode("bca") == "abc"
    assert decode_cyclic("bca") == "abc"


def test_r1_decode_quatro_caracteres():
    # Limite: um grupo completo mais um grupo incompleto de 1 elemento
    assert decode_cyclic("bcad") == "abcd"


def test_r1_decode_cinco_caracteres():
    # Limite: grupo completo mais grupo incompleto de 2 elementos
    assert decode_cyclic("bcaed") == "abced"


def test_r1_decode_seis_caracteres():
    # Limite: exatamente dois grupos completos
    assert decode_cyclic("bcaefd") == "abcdef"


def test_r1_decode_sete_caracteres():
    # Limite: dois grupos completos mais um grupo de 1 elemento
    assert decode_cyclic("bcaefdg") == "abcdefg"


def test_r1_decode_string_longa_multiplos_grupos():
    # Laço com muitas iterações
    original = "abcdefghijklmnopqrstuvwxyz"
    encoded = encode_cyclic(original)
    assert decode_cyclic(encoded) == original


def test_r1_decode_retorna_string():
    # Tipo de retorno
    assert isinstance(decode_cyclic("bca"), str)


def test_r1_decode_preserva_caracteres_especiais():
    original = "a b!c#1"
    encoded = encode_cyclic(original)
    assert decode_cyclic(encoded) == original


def test_r1_decode_preserva_unicode():
    original = "áéíóúçãõ"
    encoded = encode_cyclic(original)
    assert decode_cyclic(encoded) == original


def test_r1_decode_string_com_espacos():
    original = "   "
    encoded = encode_cyclic(original)
    assert decode_cyclic(encoded) == original


def test_r1_decode_e_inverso_de_encode_para_tamanhos_0_a_20():
    # Cobre todos os restos módulo 3 em múltiplas quantidades de grupos
    for n in range(0, 21):
        original = "".join(chr(ord("a") + (i % 26)) for i in range(n))
        assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_decode_usa_encode_duas_vezes_em_grupos_de_tres():
    # Comportamento atual: decode(s) == encode(encode(s)).
    # Para grupos completos de 3, encode aplica rotação à esquerda;
    # aplicar duas vezes equivale a rotação de 2 posições, ou seja, a inversa.
    assert decode_cyclic("bca") == encode_cyclic(encode_cyclic("bca"))
    assert decode_cyclic("bca") == "abc"


def test_r1_decode_nao_altera_entrada_string_imutavel():
    # Strings são imutáveis; garante que a chamada não lança exceção e a entrada permanece
    entrada = "bcaefd"
    resultado = decode_cyclic(entrada)
    assert entrada == "bcaefd"
    assert resultado == "abcdef"


@pytest.mark.parametrize(
    "encoded, expected",
    [
        ("", ""),
        ("x", "x"),
        ("xy", "xy"),
        ("bca", "abc"),
        ("bcad", "abcd"),
        ("bcaed", "abced"),
        ("bcaefd", "abcdef"),
    ],
)
def test_r1_decode_valores_fixados(encoded, expected):
    assert decode_cyclic(encoded) == expected
