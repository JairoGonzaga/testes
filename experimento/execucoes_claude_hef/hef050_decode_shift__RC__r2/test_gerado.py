import pytest

from alvo import decode_shift, encode_shift


# ---------------------------------------------------------------------------
# R1 — decode_shift recebe string codificada por encode_shift e devolve a
# string decodificada (deslocamento de -5 no alfabeto, módulo 26, a..z).
# ---------------------------------------------------------------------------


def test_r1_decodifica_string_simples():
    # "fghij" foi gerada por encode_shift("abcde")
    assert decode_shift("fghij") == "abcde"


def test_r1_decodifica_palavra_completa():
    # Valor fixado a partir do comportamento atual do código.
    assert decode_shift("mjqqt") == "hello"


def test_r1_decodifica_alfabeto_inteiro():
    assert decode_shift("vwxyzabcdefghijklmnopqrstu") == "qrstuvwxyzabcdefghijklmnop"


def test_r1_decodifica_string_vazia():
    assert decode_shift("") == ""


# Valores-limite do alfabeto: início (a) e fim (z) em ambos os lados do módulo.

def test_r1_limite_inferior_a_decodifica_para_v():
    # 'a' (97) - 5 = 92 -> módulo 26 volta para 'v'
    assert decode_shift("a") == "v"


def test_r1_limite_inferior_e_decodifica_para_z():
    # 'e' - 5 -> 'z' (wrap-around)
    assert decode_shift("e") == "z"


def test_r1_limite_superior_f_decodifica_para_a():
    # 'f' - 5 -> 'a' (sem wrap-around)
    assert decode_shift("f") == "a"


def test_r1_limite_superior_z_decodifica_para_u():
    assert decode_shift("z") == "u"


def test_r1_wrap_around_com_todas_as_letras_de_entrada():
    for letra in "abcdefghijklmnopqrstuvwxyz":
        esperado = chr(((ord(letra) - 5 - ord("a")) % 26) + ord("a"))
        assert decode_shift(letra) == esperado


# Caracteres fora de a..z: o código aplica a mesma fórmula, sem validação.

def test_r1_maiuscula_e_tratada_pela_formula_sem_validacao():
    # 'A' (65) - 5 - 97 = -37 -> % 26 = 15 -> chr(97 + 15) = 'p'
    assert decode_shift("A") == "p"






def test_r1_mistura_letras_e_caracteres_especiais_preserva_tamanho():
    entrada = "a!z 9"
    saida = decode_shift(entrada)
    assert len(saida) == len(entrada)
    assert saida == "v" + chr(((ord("!") - 5 - ord("a")) % 26) + ord("a")) + "u" + \
        chr(((ord(" ") - 5 - ord("a")) % 26) + ord("a")) + \
        chr(((ord("9") - 5 - ord("a")) % 26) + ord("a"))


# Entrada de tipo inválido: o código itera sobre a string, então None levanta TypeError.

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        decode_shift(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        decode_shift(123)


# Propriedade de ida e volta com encode_shift (fixa a relação entre as funções).

def test_r1_round_trip_encode_depois_decode_retorna_original():
    original = "hello"
    assert decode_shift(encode_shift(original)) == original


def test_r1_round_trip_alfabeto_completo():
    original = "abcdefghijklmnopqrstuvwxyz"
    assert decode_shift(encode_shift(original)) == original
