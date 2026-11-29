import pytest

from alvo import decode_cyclic, encode_cyclic


# R1 — decode_cyclic(encode_cyclic(s)) deve reproduzir s.
# Implementação atual: decode_cyclic(s) == encode_cyclic(encode_cyclic(s)).
# Para grupos de tamanho 3, aplicar o ciclo duas vezes equivale a um ciclo inverso
# (rotação de 2 à esquerda == rotação de 1 à direita). Grupos de tamanho < 3
# não são alterados por encode, portanto também não são alterados por decode.


# ---------- R1: caminho de grupo completo (len == 3) ----------





def test_r1_decode_roundtrip_grupo_de_tres():
    assert decode_cyclic(encode_cyclic("abc")) == "abc"


def test_r1_decode_roundtrip_dois_grupos_completos():
    assert decode_cyclic(encode_cyclic("abcdef")) == "abcdef"


def test_r1_decode_roundtrip_varios_grupos_completos():
    s = "abcdefghijkl"
    assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_decode_roundtrip_caracteres_repetidos_no_grupo():
    assert decode_cyclic(encode_cyclic("aaa")) == "aaa"
    assert decode_cyclic(encode_cyclic("aab")) == "aab"
    assert decode_cyclic(encode_cyclic("aba")) == "aba"


# ---------- R1: caminho de grupo incompleto (len < 3) ----------

def test_r1_decode_tamanho_1_nao_e_alterado():
    assert decode_cyclic("a") == "a"


def test_r1_decode_tamanho_2_nao_e_alterado():
    assert decode_cyclic("ab") == "ab"


def test_r1_decode_roundtrip_tamanho_1():
    assert decode_cyclic(encode_cyclic("x")) == "x"


def test_r1_decode_roundtrip_tamanho_2():
    assert decode_cyclic(encode_cyclic("xy")) == "xy"


def test_r1_decode_roundtrip_resto_um_apos_grupos_completos():
    # 4 caracteres: grupo completo + grupo de tamanho 1
    assert decode_cyclic(encode_cyclic("abcd")) == "abcd"


def test_r1_decode_roundtrip_resto_dois_apos_grupos_completos():
    # 5 caracteres: grupo completo + grupo de tamanho 2
    assert decode_cyclic(encode_cyclic("abcde")) == "abcde"


# ---------- R1: valores-limite de comprimento ----------

def test_r1_decode_string_vazia():
    assert decode_cyclic("") == ""


def test_r1_roundtrip_string_vazia():
    assert decode_cyclic(encode_cyclic("")) == ""


def test_r1_limite_abaixo_do_grupo_len_2():
    assert decode_cyclic(encode_cyclic("ab")) == "ab"


def test_r1_limite_exato_do_grupo_len_3():
    assert decode_cyclic(encode_cyclic("abc")) == "abc"


def test_r1_limite_acima_do_grupo_len_4():
    assert decode_cyclic(encode_cyclic("abcd")) == "abcd"


def test_r1_limite_multiplo_de_grupo_len_6():
    assert decode_cyclic(encode_cyclic("abcdef")) == "abcdef"


def test_r1_limite_nao_multiplo_len_7():
    assert decode_cyclic(encode_cyclic("abcdefg")) == "abcdefg"


# ---------- R1: conteúdo de caracteres ----------

def test_r1_decode_espacos_e_pontuacao():
    s = "a b,c!"
    assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_decode_caracteres_unicode():
    s = "çãõéü日本語"
    assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_decode_digitos():
    s = "0123456789"
    assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_decode_string_longa():
    s = "abcdefghijklmnopqrstuvwxyz" * 20
    assert decode_cyclic(encode_cyclic(s)) == s


# ---------- R1: valores de saída fixados (comportamento atual) ----------

def test_r1_saida_fixa_decode_tamanho_4():
    # encode("abcd") == "bcad"; decode("abcd") == encode(encode("abcd")) == "cabd"
    assert decode_cyclic("abcd") == "cabd"


def test_r1_saida_fixa_decode_tamanho_0():
    assert decode_cyclic("") == ""


def test_r1_saida_fixa_decode_tamanho_1():
    assert decode_cyclic("z") == "z"


# ---------- Entradas inválidas ----------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        decode_cyclic(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        decode_cyclic(123)


def test_r1_entrada_lista_levanta_type_error():
    with pytest.raises(TypeError):
        decode_cyclic(["a", "b", "c"])


# ---- testes adicionais (rodada 1) ----
from alvo import decode_cyclic, encode_cyclic


# R1 — mutação na fórmula de número de grupos ((len(s) + 2) // 3 -> (len(s) + 3) // 3)

def test_r1_fixa_saida_encode_tamanho_1_limite_numero_grupos():
    # Limite inferior: len(s) == 1 deve gerar exatamente 1 grupo
    assert encode_cyclic("a") == "a"


def test_r1_fixa_saida_encode_tamanho_2_limite_numero_grupos():
    assert encode_cyclic("ab") == "ab"


def test_r1_fixa_saida_encode_tamanho_3_limite_numero_grupos():
    assert encode_cyclic("abc") == "bca"


def test_r1_fixa_saida_encode_tamanho_4_limite_numero_grupos():
    assert encode_cyclic("abcd") == "bcad"




def test_r1_fixa_saida_encode_tamanho_6_limite_numero_grupos():
    assert encode_cyclic("abcdef") == "bcaefd"


def test_r1_fixa_saida_encode_tamanho_7_limite_numero_grupos():
    assert encode_cyclic("abcdefg") == "bcaefdg"




def test_r1_fixa_saida_encode_tamanho_9_limite_numero_grupos():
    assert encode_cyclic("abcdefghi") == "bcaefdhig"


def test_r1_fixa_saida_encode_tamanho_10_limite_numero_grupos():
    assert encode_cyclic("abcdefghij") == "bcaefdhigj"








def test_r1_roundtrip_resto_um_varios_tamanhos():
    for n in (1, 4, 7, 10, 13, 16):
        s = "".join(chr(ord("a") + (i % 26)) for i in range(n))
        assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_roundtrip_resto_dois_varios_tamanhos():
    for n in (2, 5, 8, 11, 14):
        s = "".join(chr(ord("a") + (i % 26)) for i in range(n))
        assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_roundtrip_resto_zero_varios_tamanhos():
    for n in (3, 6, 9, 12, 15):
        s = "".join(chr(ord("a") + (i % 26)) for i in range(n))
        assert decode_cyclic(encode_cyclic(s)) == s


# ---- testes adicionais (rodada 2) ----
from alvo import decode_cyclic, encode_cyclic


def _oraculo_encode(s):
    # Referência independente: rotaciona à esquerda cada bloco completo de 3
    # caracteres e deixa intacto o bloco final incompleto (se houver).
    partes = []
    for i in range(0, len(s), 3):
        bloco = s[i:i + 3]
        if len(bloco) == 3:
            bloco = bloco[1:] + bloco[0]
        partes.append(bloco)
    return "".join(partes)


def _oraculo_decode(s):
    # Inverso independente: rotaciona à direita cada bloco completo de 3.
    partes = []
    for i in range(0, len(s), 3):
        bloco = s[i:i + 3]
        if len(bloco) == 3:
            bloco = bloco[-1] + bloco[:-1]
        partes.append(bloco)
    return "".join(partes)


def _amostra(n):
    return "".join(chr(ord("a") + (i % 26)) for i in range(n))


def test_r1_encode_coincide_com_oraculo_tamanho_5_resto_dois():
    s = "abcde"
    assert encode_cyclic(s) == _oraculo_encode(s)


def test_r1_encode_coincide_com_oraculo_tamanho_8_resto_dois():
    s = "abcdefgh"
    assert encode_cyclic(s) == _oraculo_encode(s)


def test_r1_encode_coincide_com_oraculo_tamanho_4_resto_um():
    s = "abcd"
    assert encode_cyclic(s) == _oraculo_encode(s)


def test_r1_encode_coincide_com_oraculo_tamanho_7_resto_um():
    s = "abcdefg"
    assert encode_cyclic(s) == _oraculo_encode(s)


def test_r1_encode_coincide_com_oraculo_tamanho_10_resto_um():
    s = "abcdefghij"
    assert encode_cyclic(s) == _oraculo_encode(s)


def test_r1_encode_coincide_com_oraculo_varios_comprimentos_resto_um():
    for n in (1, 4, 7, 10, 13, 16, 19):
        s = _amostra(n)
        assert encode_cyclic(s) == _oraculo_encode(s), n


def test_r1_encode_coincide_com_oraculo_varios_comprimentos_resto_dois():
    for n in (2, 5, 8, 11, 14, 17, 20):
        s = _amostra(n)
        assert encode_cyclic(s) == _oraculo_encode(s), n


def test_r1_encode_coincide_com_oraculo_varios_comprimentos_resto_zero():
    for n in (3, 6, 9, 12, 15, 18):
        s = _amostra(n)
        assert encode_cyclic(s) == _oraculo_encode(s), n


def test_r1_decode_coincide_com_inverso_oraculo_resto_um():
    for n in (4, 7, 10, 13):
        s = _amostra(n)
        codificado = encode_cyclic(s)
        assert decode_cyclic(codificado) == _oraculo_decode(codificado), n


def test_r1_decode_coincide_com_inverso_oraculo_resto_dois():
    for n in (5, 8, 11, 14):
        s = _amostra(n)
        codificado = encode_cyclic(s)
        assert decode_cyclic(codificado) == _oraculo_decode(codificado), n


def test_r1_decode_coincide_com_inverso_oraculo_resto_zero():
    for n in (3, 6, 9, 12):
        s = _amostra(n)
        codificado = encode_cyclic(s)
        assert decode_cyclic(codificado) == _oraculo_decode(codificado), n


def test_r1_decode_string_com_resto_um_nao_exige_tamanho_extra():
    # Para comprimento 4, a segunda aplicação do encode não pode criar
    # nem remover caracteres: o resultado deve ter o mesmo comprimento.
    s = _amostra(4)
    assert len(decode_cyclic(s)) == len(s)


def test_r1_decode_string_com_resto_dois_preserva_comprimento():
    s = _amostra(5)
    assert len(decode_cyclic(s)) == len(s)


def test_r1_decode_preserva_multiconjunto_de_caracteres_resto_um():
    s = _amostra(10)
    assert sorted(decode_cyclic(s)) == sorted(s)


def test_r1_decode_preserva_multiconjunto_de_caracteres_resto_dois():
    s = _amostra(11)
    assert sorted(decode_cyclic(s)) == sorted(s)
