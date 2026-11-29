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


# ---- testes adicionais (rodada 1) ----
import pytest

from alvo import decode_cyclic, encode_cyclic


# Valores esperados fixados a partir do código atual (versão correta).
# Cada teste compara com saída literal, para que qualquer alteração na
# quantidade de grupos processados em encode_cyclic seja detectada.


def test_r1_resto_zero_tamanho_seis_saida_literal_de_encode():
    # len % 3 == 0 com dois grupos completos: encode("abcdef") == "bcaefd"
    assert encode_cyclic("abcdef") == "bcaefd"


def test_r1_resto_um_tamanho_quatro_saida_literal_de_encode():
    # len == 4: grupos "abc" e "d"
    assert encode_cyclic("abcd") == "bcad"




def test_r1_tamanho_nove_saida_literal_de_encode():
    # len == 9: três grupos completos
    assert encode_cyclic("abcdefghi") == "bcaefdhig"


def test_r1_tamanho_dez_saida_literal_de_encode():
    # len == 10: três grupos completos + grupo de 1
    assert encode_cyclic("abcdefghij") == "bcaefdhigj"


def test_r1_tamanho_onze_saida_literal_de_encode():
    # len == 11: três grupos completos + grupo de 2
    assert encode_cyclic("abcdefghijk") == "bcaefdhigjk"


def test_r1_decode_tamanho_quatro_saida_literal():
    assert decode_cyclic("abcd") == "cabd"






def test_r1_roundtrip_tamanhos_de_um_a_doze():
    # Fixa que decode(encode(x)) == x para todos os restos módulo 3
    for n in range(1, 13):
        texto = "".join(chr(ord("a") + i) for i in range(n))
        assert decode_cyclic(encode_cyclic(texto)) == texto


def test_r1_encode_tamanho_grande_com_resto_um():
    # len == 31 (31 % 3 == 1): grupo final de um caractere deve ficar intacto
    texto = "abcdefghijklmnopqrstuvwxyzABCDE"
    assert encode_cyclic(texto)[-1] == "E"
    assert len(encode_cyclic(texto)) == 31


def test_r1_encode_tamanho_grande_com_resto_dois():
    # len == 32 (32 % 3 == 2): grupo final de dois caracteres intacto
    texto = "abcdefghijklmnopqrstuvwxyzABCDEF"
    assert encode_cyclic(texto)[-2:] == "EF"
    assert len(encode_cyclic(texto)) == 32


# ---- testes adicionais (rodada 2) ----
import pytest

from alvo import decode_cyclic, encode_cyclic


def test_r1_encode_tamanho_multiplo_de_tres_nao_gera_grupo_extra_nao_vazio():
    # len == 6: encode deve rotacionar exatamente os dois grupos completos
    texto = "abcdef"
    esperado = encode_cyclic("abc") + encode_cyclic("def")
    assert encode_cyclic(texto) == esperado


def test_r1_encode_resto_um_mantem_ultimo_caractere_intacto():
    # len == 4: último grupo tem 1 caractere e não é rotacionado
    assert encode_cyclic("abcd")[-1] == "d"


def test_r1_encode_resto_dois_mantem_ultimos_dois_intactos():
    # len == 5: último grupo tem 2 caracteres e não é rotacionado
    assert encode_cyclic("abcde")[-2:] == "de"


def test_r1_encode_preserva_comprimento_para_todos_os_restos():
    # Comprimento do resultado deve ser igual ao da entrada
    for n in range(0, 20):
        texto = "".join(chr(ord("a") + (i % 26)) for i in range(n))
        assert len(encode_cyclic(texto)) == n


def test_r1_encode_grupo_completo_e_rotacionado_a_esquerda():
    # Um grupo completo "xyz" vira "yzx"
    assert encode_cyclic("xyz") == "yzx"


def test_r1_decode_grupo_completo_equivale_a_duas_rotacoes():
    # decode("xyz") == encode(encode("xyz")) == encode("yzx") == "zxy"
    assert decode_cyclic("xyz") == "zxy"


def test_r1_decode_resto_um_mantem_ultimo_caractere():
    assert decode_cyclic("abcd")[-1] == "d"
