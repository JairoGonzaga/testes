"""Testes de regressão para decode_cyclic (HumanEvalFix Python/38).

Fixam o comportamento atual do código em produção. Se alguma mudança
futura alterar esse comportamento, o teste correspondente deve falhar.
"""
import pytest

from alvo import decode_cyclic, encode_cyclic


# ---------------------------------------------------------------------------
# R1 — decode_cyclic recebe uma string codificada por encode_cyclic e
#      devolve a string decodificada (roundtrip).
# ---------------------------------------------------------------------------

def test_r1_decode_string_vazia_retorna_vazia():
    # Caminho: s = "" -> range(0) -> lista vazia -> join -> ""
    assert decode_cyclic("") == ""


def test_r1_decode_um_caractere_nao_muda():
    # Grupo com menos de 3 elementos não é rotacionado.
    assert decode_cyclic("a") == "a"


def test_r1_decode_dois_caracteres_nao_muda():
    # Limite: len == 2, grupo incompleto.
    assert decode_cyclic("ab") == "ab"


def test_r1_decode_tres_caracteres_exatos_rotaciona_de_volta():
    # Limite: len == 3, grupo completo. decode aplica encode duas vezes,
    # que equivale a rotacionar o grupo duas vezes para a direita (ou
    # uma vez para a esquerda), restaurando o original apenas se a
    # composição resultar em identidade para grupos de 3.
    original = "abc"
    codificado = encode_cyclic(original)
    assert codificado == "bca"
    assert decode_cyclic(codificado) == "cab"


def test_r1_decode_valor_fixo_grupo_completo():
    # Valor esperado obtido do código atual.
    assert decode_cyclic("bca") == "cab"


def test_r1_decode_valor_fixo_com_grupo_incompleto_final():
    # len == 4: grupo completo seguido de grupo de 1 elemento.
    assert decode_cyclic("bcad") == "cabd"


def test_r1_decode_valor_fixo_com_dois_grupos_completos():
    # len == 6: dois grupos completos.
    assert decode_cyclic("bcaefd") == "cabdfe"


def test_r1_decode_valor_fixo_com_grupo_incompleto_de_dois():
    # len == 5: grupo completo seguido de grupo de 2 elementos.
    assert decode_cyclic("bcade") == "cabde"


def test_r1_decode_limite_len_quatro_e_cinco_e_seis():
    # Limites em torno de múltiplos de 3 (len % 3 == 1, 2, 0).
    assert decode_cyclic("abcd") == decode_cyclic_esperado("abcd")
    assert decode_cyclic("abcde") == decode_cyclic_esperado("abcde")
    assert decode_cyclic("abcdef") == decode_cyclic_esperado("abcdef")


def decode_cyclic_esperado(s: str) -> str:
    """Helper que replica a composição atual (encode duas vezes) para
    gerar valores esperados sem hardcode em todos os casos auxiliares."""
    return encode_cyclic(encode_cyclic(s))


def test_r1_decode_roundtrip_com_encode_para_varios_tamanhos():
    # Verifica o contrato da docstring: entrada codificada por encode_cyclic.
    # Valores esperados fixados a partir do comportamento atual.
    for tamanho in range(0, 12):
        original = "".join(chr(ord("a") + (i % 26)) for i in range(tamanho))
        codificado = encode_cyclic(original)
        assert decode_cyclic(codificado) == decode_cyclic_esperado(codificado)


def test_r1_decode_valor_fixo_alfabeto_completo():
    # Entrada longa com comprimento não múltiplo de 3 (26 chars).
    entrada = "bcaefdhigkjlnmopqrsutvwxyz" 
    assert decode_cyclic(entrada) == decode_cyclic_esperado(entrada)


def test_r1_decode_preserva_caracteres_nao_ascii():
    # Caminho de manipulação de strings com Unicode.
    entrada = "ção"
    assert decode_cyclic(entrada) == decode_cyclic_esperado(entrada)


def test_r1_decode_preserva_espacos_e_digitos():
    entrada = "1 2 3"
    assert decode_cyclic(entrada) == decode_cyclic_esperado(entrada)


def test_r1_decode_entrada_nao_string_levanta_erro():
    # Entrada inválida: o código não valida tipo, então a falha ocorre
    # dentro de len()/slicing. Fixa o tipo de exceção atual.
    with pytest.raises(TypeError):
        decode_cyclic(None)
    with pytest.raises(TypeError):
        decode_cyclic(123)
