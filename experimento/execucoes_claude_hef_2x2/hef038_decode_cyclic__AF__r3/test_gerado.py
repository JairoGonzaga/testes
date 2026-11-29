import pytest

from alvo import decode_cyclic, encode_cyclic


# R1 — decode_cyclic recebe uma string codificada por encode_cyclic e retorna a string decodificada.

def test_r1_roundtrip_grupo_completo():
    # String com comprimento múltiplo de 3: encode seguido de decode deve retornar a original.
    original = "abcdef"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_decodifica_um_grupo_de_tres_caracteres():
    # "abc" é codificado como "bca" (cada grupo de 3 é rotacionado à esquerda).
    assert decode_cyclic("bca") == "abc"


def test_r1_decodifica_valor_conhecido_com_resto():
    # Codificação de "helloworld" por encode_cyclic: grupos "hel","low","orl","d".
    encoded = encode_cyclic("helloworld")
    assert decode_cyclic(encoded) == "helloworld"


def test_r1_string_vazia():
    # Fronteira: string vazia codificada e decodificada permanece vazia.
    assert decode_cyclic("") == ""
    assert decode_cyclic(encode_cyclic("")) == ""


def test_r1_um_caractere_inalterado():
    # Fronteira: grupo com menos de 3 caracteres não é rotacionado.
    assert decode_cyclic("a") == "a"
    assert decode_cyclic(encode_cyclic("a")) == "a"


def test_r1_dois_caracteres_inalterados():
    # Fronteira: grupo final com 2 caracteres não é rotacionado.
    assert decode_cyclic("ab") == "ab"
    assert decode_cyclic(encode_cyclic("ab")) == "ab"


def test_r1_grupo_final_incompleto_nao_e_alterado():
    # Grupo completo "abc" + grupo incompleto "de": só o primeiro é rotacionado.
    original = "abcde"
    assert decode_cyclic(encode_cyclic(original)) == original


@pytest.mark.parametrize(
    "original",
    [
        "a",
        "ab",
        "abc",
        "abcd",
        "abcde",
        "abcdef",
        "abcdefg",
        "hello world",
        "12345678901234567890",
        "áéíóúçãõ",
    ],
)
def test_r1_roundtrip_parametrizado(original):
    # Propriedade: decode_cyclic(encode_cyclic(x)) == x para diversos tamanhos e conteúdos.
    assert decode_cyclic(encode_cyclic(original)) == original
