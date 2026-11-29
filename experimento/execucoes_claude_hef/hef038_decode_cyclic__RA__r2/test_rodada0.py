import pytest

from alvo import decode_cyclic, encode_cyclic


# ---------------------------------------------------------------------------
# R1 — decode_cyclic recebe string codificada por encode_cyclic e retorna a
# string decodificada. Implementação atual: encode_cyclic(encode_cyclic(s)).
# ---------------------------------------------------------------------------


def test_r1_string_vazia_retorna_vazia():
    # Limite inferior: len(s) == 0 -> nenhum grupo, retorno vazio.
    assert decode_cyclic("") == ""


def test_r1_um_caractere_permanece_igual():
    # Grupo com 1 elemento (menor que 3) nao e ciclado.
    assert decode_cyclic("a") == "a"


def test_r1_dois_caracteres_permanecem_iguais():
    # Grupo com 2 elementos (menor que 3) nao e ciclado.
    assert decode_cyclic("ab") == "ab"


def test_r1_tres_caracteres_codificados_sao_decodificados():
    # Limite exato do tamanho de grupo: len == 3 e ciclado.
    # encode("abc") == "bca"; decode("bca") deve voltar "abc".
    assert decode_cyclic("bca") == "abc"


def test_r1_tres_caracteres_valor_fixo():
    # Valor concreto devolvido pelo codigo atual.
    assert decode_cyclic("xyz") == "zxy"


def test_r1_quatro_caracteres_grupo_completo_mais_resto():
    # Primeiro grupo de 3 ciclado, resto de 1 caractere preservado.
    assert decode_cyclic("bcaa") == "abca"


def test_r1_cinco_caracteres_grupo_completo_mais_resto_de_dois():
    # Resto de 2 caracteres nao e ciclado.
    assert decode_cyclic("bcade") == "abcde"


def test_r1_seis_caracteres_dois_grupos_completos():
    assert decode_cyclic("bcaefd") == "abcdef"


def test_r1_sete_caracteres_dois_grupos_e_resto_de_um():
    assert decode_cyclic("bcaefdg") == "abcdefg"


def test_r1_roundtrip_encode_depois_decode_retorna_original():
    # Propriedade: decode(encode(s)) == s, para tamanhos que cruzam limites.
    for s in ["", "a", "ab", "abc", "abcd", "abcde", "abcdef", "abcdefg",
              "hello world", "The quick brown fox"]:
        assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_decode_de_string_nao_codificada_de_tres_caracteres():
    # Comportamento atual sobre entrada arbitraria (nao codificada):
    # decode e encode(encode(s)) aplicam rotacao 2 vezes -> rotacao reversa.
    assert decode_cyclic("abc") == "cab"


def test_r1_caracteres_unicode_sao_tratados_como_caracteres():
    # Cada caractere Unicode conta como um elemento de grupo.
    assert decode_cyclic(encode_cyclic("ãéí")) == "ãéí"


def test_r1_espacos_e_pontuacao_sao_preservados():
    s = "a b, c!"
    assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_entrada_none_levanta_type_error():
    # Entrada invalida: len(None) falha dentro de encode_cyclic.
    with pytest.raises(TypeError):
        decode_cyclic(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        decode_cyclic(123)
