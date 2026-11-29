import pytest
from alvo import solve


# R1 — Letras têm o case invertido; demais caracteres são mantidos.
def test_r1_inverte_case_de_letras_minusculas_para_maiusculas():
    assert solve("ab") == "AB"


def test_r1_inverte_case_de_letras_maiusculas_para_minusculas():
    assert solve("AB") == "ab"


def test_r1_inverte_case_em_string_mista_com_simbolos():
    assert solve("#a@C") == "#A@c"


def test_r1_mantem_caracteres_nao_letra_quando_ha_letras():
    # Dígitos e símbolos permanecem nas mesmas posições.
    assert solve("1a2B3") == "1A2b3"


def test_r1_inverte_case_preservando_posicoes_de_nao_letras():
    assert solve("a-b_C") == "A-B_c"


# R1 + R2 — Quando não há letras, a string inteira é invertida.
def test_r2_string_sem_letras_e_invertida():
    assert solve("1234") == "4321"


def test_r2_string_apenas_com_simbolos_e_invertida():
    assert solve("#@!") == "!@#"


def test_r2_string_com_um_unico_nao_letra_permanece_igual():
    # Invertendo uma string de um caractere, o resultado é o próprio caractere.
    assert solve("7") == "7"


# Valores-limite
def test_r2_string_vazia_retorna_vazia():
    # Sem letras, a regra de inversão aplica-se e o resultado é a string vazia.
    assert solve("") == ""


def test_r1_uma_unica_letra_minuscula_vira_maiuscula():
    assert solve("a") == "A"


def test_r1_uma_unica_letra_maiuscula_vira_minuscula():
    assert solve("Z") == "z"


def test_r1_string_somente_com_uma_letra_entre_simbolos():
    assert solve("!x!") == "!X!"
