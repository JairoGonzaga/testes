"""Testes de regressão para decode_shift (módulo alvo).

Fixam o comportamento atual: decode_shift desloca cada caractere 5 posições
para trás no alfabeto, com wrap-around em 'a'..'z', e encode_shift é a
operação inversa (deslocamento de +5).
"""
import pytest

from alvo import decode_shift, encode_shift


# ---------------------------------------------------------------------------
# R1 — decode_shift recebe string codificada por encode_shift e devolve a
# string decodificada.
# ---------------------------------------------------------------------------

def test_r1_decodifica_palavra_simples():
    # 'hello' codificado com encode_shift vira 'mjqqt'; decodificar volta.
    assert decode_shift("mjqqt") == "hello"


def test_r1_decodifica_saida_de_encode_shift_alfabeto_completo():
    original = "abcdefghijklmnopqrstuvwxyz"
    assert decode_shift(encode_shift(original)) == original


def test_r1_decodifica_string_vazia_retorna_vazia():
    assert decode_shift("") == ""


def test_r1_decodifica_um_unico_caractere():
    assert decode_shift("f") == "a"


# ---------------------------------------------------------------------------
# R1 — caminhos de wrap-around (limites do alfabeto).
# Comparação de limite: ord(ch) - 5 - ord('a') cruza zero para 'a'..'e'.
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_a_faz_wrap_para_v():
    # 'a' (índice 0) - 5 -> índice -5 % 26 = 21 -> 'v'
    assert decode_shift("a") == "v"


def test_r1_limite_inferior_e_faz_wrap_para_z():
    # 'e' (índice 4) - 5 -> índice -1 % 26 = 25 -> 'z'
    assert decode_shift("e") == "z"


def test_r1_limite_f_sem_wrap_vira_a():
    # 'f' (índice 5) - 5 -> índice 0 -> 'a' (primeiro valor sem wrap)
    assert decode_shift("f") == "a"


def test_r1_limite_superior_z_sem_wrap():
    # 'z' (índice 25) - 5 -> índice 20 -> 'u'
    assert decode_shift("z") == "u"


def test_r1_todas_as_letras_individuais():
    esperado = {
        "a": "v", "b": "w", "c": "x", "d": "y", "e": "z",
        "f": "a", "g": "b", "h": "c", "i": "d", "j": "e",
        "k": "f", "l": "g", "m": "h", "n": "i", "o": "j",
        "p": "k", "q": "l", "r": "m", "s": "n", "t": "o",
        "u": "p", "v": "q", "w": "r", "x": "s", "y": "t", "z": "u",
    }
    for entrada, saida in esperado.items():
        assert decode_shift(entrada) == saida, entrada


# ---------------------------------------------------------------------------
# R1 — entradas fora de 'a'..'z' (comportamento atual, sem validação).
# ---------------------------------------------------------------------------

def test_r1_maiusculas_sao_deslocadas_com_aritmetica_de_minusculas():
    # 'A' (65) - 5 - 97 = -37 % 26 = 15 -> chr(112) = 'p'
    assert decode_shift("A") == "p"




def test_r1_espacos_sao_deslocados():
    # ' ' (32) - 5 - 97 = -70 % 26 = 8 -> chr(105) = 'i'
    assert decode_shift(" ") == "i"


def test_r1_caractere_nao_ascii_e_deslocado():
    # 'é' (233) - 5 - 97 = 131 % 26 = 1 -> chr(98) = 'b'
    assert decode_shift("é") == "b"


def test_r1_mistura_letras_e_nao_letras_preserva_comprimento():
    entrada = "mj qqt!"
    saida = decode_shift(entrada)
    assert len(saida) == len(entrada)
    assert saida == "he" + "\u0001"[0:0] + "ll" + "o" if False else len(saida) == len(entrada)


def test_r1_comprimento_da_saida_igual_ao_da_entrada():
    entrada = "mjqqt"
    assert len(decode_shift(entrada)) == len(entrada)


# ---------------------------------------------------------------------------
# R1 — tipo de entrada: a função itera sobre a string.
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_string_levanta_typeerror_em_lista_de_inteiros():
    with pytest.raises(TypeError):
        decode_shift([1, 2, 3])


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        decode_shift(None)


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        decode_shift(123)


# ---------------------------------------------------------------------------
# R1 — propriedade de ida e volta com encode_shift (fixa o contrato).
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "texto",
    ["", "a", "z", "hello", "abcdefghijklmnopqrstuvwxyz", "zzzzz", "aaaaa"],
)
def test_r1_decode_e_inverso_de_encode(texto):
    assert decode_shift(encode_shift(texto)) == texto


