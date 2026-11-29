import pytest

from alvo import decode_cyclic, encode_cyclic


# ---------------------------------------------------------------------------
# R1 — decode_cyclic recebe uma string codificada por encode_cyclic e devolve
# a string decodificada. Implementação atual: encode_cyclic(encode_cyclic(s)).
# ---------------------------------------------------------------------------


def test_r1_string_vazia_retorna_vazia():
    # Caminho: lista de grupos vazia -> "".join([]) == ""
    assert decode_cyclic("") == ""


def test_r1_um_caractere_nao_muda():
    # Grupo com menos de 3 elementos não é rotacionado
    assert decode_cyclic("a") == "a"


def test_r1_dois_caracteres_nao_mudam():
    # Limite: len == 2 (grupo incompleto)
    assert decode_cyclic("ab") == "ab"


def test_r1_tres_caracteres_rotacao_dupla_volta_ao_original():
    # Limite: len == 3 (primeiro grupo completo); decode aplica rotação 2x
    # encode("abc") == "bca"; decode("bca") == "abc"
    assert decode_cyclic("bca") == "abc"


def test_r1_tres_caracteres_entrada_direta():
    # Valor esperado pelo código atual: decode("abc") == "cab"
    assert decode_cyclic("abc") == "cab"


def test_r1_quatro_caracteres_grupo_incompleto_no_final():
    # Limite: len == 4 -> grupo completo + grupo de 1 caractere
    assert decode_cyclic("abcd") == "cabd"


def test_r1_cinco_caracteres_grupo_incompleto_de_dois():
    # len == 5 -> grupos "abc" e "de"
    assert decode_cyclic("abcde") == "cabde"


def test_r1_seis_caracteres_dois_grupos_completos():
    # len == 6 -> dois grupos completos (limite de múltiplo de 3)
    assert decode_cyclic("abcdef") == "cabfde"


def test_r1_sete_caracteres_grupo_final_de_um():
    # len == 7 -> dois grupos completos + grupo de 1
    assert decode_cyclic("abcdefg") == "cabfdeg"


def test_r1_roundtrip_encode_depois_decode_restaura_original():
    # Propriedade fixada: decode é inverso de encode para o comportamento atual
    for texto in ["", "a", "ab", "abc", "abcd", "hello world", "abcdefghij"]:
        assert decode_cyclic(encode_cyclic(texto)) == texto


def test_r1_decode_igual_a_encode_aplicado_duas_vezes():
    # Fixa a implementação: decode_cyclic(s) == encode_cyclic(encode_cyclic(s))
    for texto in ["", "x", "xy", "xyz", "xyzw", "xyzuv", "xyzuvw"]:
        assert decode_cyclic(texto) == encode_cyclic(encode_cyclic(texto))


def test_r1_caracteres_especiais_e_unicode():
    # Entrada não alfabética e Unicode: rotação atua sobre caracteres
    assert decode_cyclic("!@#") == "#!@"
    assert decode_cyclic("ãéí") == "íãé"


def test_r1_espacos_sao_tratados_como_caracteres():
    assert decode_cyclic("a b") == "ba "


def test_r1_entrada_nao_string_levanta_erro():
    # Entradas inválidas: o código usa len() e fatiamento, então None falha
    with pytest.raises(TypeError):
        decode_cyclic(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        decode_cyclic(123)
