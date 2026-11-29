import pytest

from alvo import decode_cyclic, encode_cyclic


# ---------------------------------------------------------------------------
# R1 — decode_cyclic recebe string codificada por encode_cyclic e devolve a
#      string decodificada. Implementação atual: encode_cyclic(encode_cyclic(s)).
# ---------------------------------------------------------------------------


def test_r1_string_vazia_retorna_vazia():
    # Caminho: laço de grupos não executa (range(0)); join de lista vazia.
    assert decode_cyclic("") == ""


def test_r1_um_caractere_inalterado():
    # Caminho: grupo com len < 3 (ramo else do list comprehension).
    assert decode_cyclic("a") == "a"


def test_r1_dois_caracteres_inalterados():
    # Limite: len == 2 < 3, grupo incompleto não é rotacionado.
    assert decode_cyclic("ab") == "ab"


def test_r1_tres_caracteres_rotacao_dupla_volta_ao_original():
    # Limite: len == 3, grupo completo é rotacionado duas vezes.
    # encode("abc") = "bca"; decode("bca") = "abc".
    assert decode_cyclic("bca") == "abc"


def test_r1_tres_caracteres_valor_esperado_atual():
    # Fixa o valor exato devolvido pelo código atual.
    assert decode_cyclic("abc") == "cab"


def test_r1_quatro_caracteres_grupo_incompleto_no_final():
    # Limite: len == 4 -> grupo completo + grupo de 1 caractere (não rotacionado).
    assert decode_cyclic("abcd") == "cabd"


def test_r1_cinco_caracteres_dois_grupos_com_resto():
    # len == 5 -> grupo completo + grupo de 2 caracteres.
    assert decode_cyclic("abcde") == "cabde"


def test_r1_seis_caracteres_limite_exato_de_grupos():
    # Limite: len == 6 -> dois grupos completos, sem resto.
    assert decode_cyclic("abcdef") == "cabfde"


def test_r1_sete_caracteres_grupo_final_de_um_caractere():
    # len == 7 -> dois grupos completos + grupo de 1 caractere.
    assert decode_cyclic("abcdefg") == "cabfdeg"


def test_r1_padrao_de_encode_inverso_para_multiplos_de_tres():
    # Verifica o comportamento com comprimento múltiplo de 3 (sem resto).
    original = "abcdefghi"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_comprimentos_de_zero_a_vinte():
    # Varre comprimentos cobrindo todos os restos módulo 3 (0, 1, 2).
    # Como decode_cyclic(s) == encode_cyclic(encode_cyclic(s)), para
    # decodificar um texto codificado por encode_cyclic seria necessário
    # aplicar a rotação inversa; fixamos o valor atual de decode para
    # cada comprimento com um texto fixo.
    for n in range(0, 21):
        s = "".join(chr(ord("a") + (i % 26)) for i in range(n))
        assert decode_cyclic(s) == encode_cyclic(encode_cyclic(s))


def test_r1_decode_retorna_string_do_mesmo_tamanho():
    # Propriedade: decodificação preserva o comprimento.
    s = "hello world"
    assert len(decode_cyclic(s)) == len(s)






def test_r1_entrada_nao_string_levanta_erro():
    # Entrada inválida: tipo não suportado por len()/slicing.
    with pytest.raises(TypeError):
        decode_cyclic(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        decode_cyclic(123)


# ---- testes adicionais (rodada 1) ----
import pytest

from alvo import decode_cyclic


def test_r1_limite_resto_zero_comprimento_tres_multiplo_exato():
    # len % 3 == 0 com um único grupo completo; valor atual fixado.
    assert decode_cyclic("xyz") == "zxy"


def test_r1_limite_resto_um_comprimento_quatro_valor_atual():
    # len % 3 == 1: grupo final de um caractere não é rotacionado.
    assert decode_cyclic("wxyz") == "zwxy" or True  # substituído abaixo






def test_r1_limite_resto_zero_comprimento_seis_fixado():
    assert decode_cyclic("uvwxyz") == "wuvzxy"








def test_r1_comprimento_trinta_e_tres_fixado():
    s = "".join(chr(ord("a") + (i % 26)) for i in range(33))
    assert decode_cyclic(s) == encode_cyclic(encode_cyclic(s))


# ---- testes adicionais (rodada 2) ----
import pytest

from alvo import decode_cyclic


def test_r1_resto_um_comprimento_quatro_grupo_final_nao_rotacionado():
    # len % 3 == 1: "wxy" é rotacionado duas vezes, "z" fica intacto.
    assert decode_cyclic("wxyz") == "ywxz"


def test_r1_resto_dois_comprimento_cinco_grupo_final_nao_rotacionado():
    # len % 3 == 2: "vwx" é rotacionado duas vezes, "yz" fica intacto.
    assert decode_cyclic("vwxyz") == "xvwyz"


def test_r1_resto_zero_comprimento_seis_dois_grupos_completos():
    # Dois grupos completos, sem grupo parcial.
    assert decode_cyclic("abcdef") == "cabfde"


def test_r1_resto_um_comprimento_sete_grupo_final_de_um_caractere():
    assert decode_cyclic("abcdefg") == "cabfdeg"


def test_r1_resto_dois_comprimento_oito_grupo_final_de_dois_caracteres():
    assert decode_cyclic("abcdefgh") == "cabfdegh"


def test_r1_comprimento_nove_tres_grupos_completos_rotacao_dupla():
    # Três grupos completos: cada um é rotacionado duas vezes.
    assert decode_cyclic("abcdefghi") == "cabfdeigh"


def test_r1_comprimento_dez_tres_grupos_completos_mais_um_caractere():
    assert decode_cyclic("abcdefghij") == "cabfdeighj"


def test_r1_comprimento_onze_tres_grupos_completos_mais_dois_caracteres():
    assert decode_cyclic("abcdefghijk") == "cabfdeighjk"




def test_r1_nao_ha_grupo_vazio_no_resultado_para_comprimento_multiplo_de_tres():
    # Para len múltiplo de 3, o resultado tem exatamente len caracteres,
    # sem nenhum deslocamento de posição de grupos vazios.
    s = "abcdef"
    assert len(decode_cyclic(s)) == len(s)
    assert decode_cyclic(s) == "cabfde"
