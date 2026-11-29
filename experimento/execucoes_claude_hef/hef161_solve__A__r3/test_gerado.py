import pytest
from alvo import solve


# R1 — Inversão de caso para letras; demais caracteres mantidos.
# Quando há letras, cada letra tem seu caso invertido e os não-letras permanecem.

def test_r1_inverte_caso_de_letras_minusculas_para_maiusculas():
    assert solve("ab") == "AB"


def test_r1_inverte_caso_de_letras_maiusculas_para_minusculas():
    assert solve("AB") == "ab"


def test_r1_inverte_caso_em_string_mista_mantendo_nao_letras():
    assert solve("#a@C") == "#A@c"


def test_r1_mantem_nao_letras_inalteradas_quando_ha_letras():
    assert solve("a1-b2") == "A1-B2"


def test_r1_inverte_cada_caractere_independentemente():
    assert solve("aBcD") == "AbCd"


def test_r1_preserva_espacos_quando_ha_letras():
    assert solve("a b") == "A B"


# R1 + R2 — Fronteira: string sem letras deve ser invertida (R2).

# R2 — Se a string não contém letras, deve ser retornada invertida.

def test_r2_inverte_string_somente_com_digitos():
    assert solve("1234") == "4321"


def test_r2_inverte_string_somente_com_simbolos():
    assert solve("#@!") == "!@#"


def test_r2_inverte_string_com_digitos_e_simbolos():
    assert solve("1#2@3") == "3@2#1"


def test_r2_inverte_string_com_espacos_sem_letras():
    assert solve("1 2 3") == "3 2 1"


# Fronteiras

def test_r2_string_vazia_sem_letras_retorna_vazia():
    # Fronteira: string vazia não contém letras; a inversão de "" é "".
    assert solve("") == ""


def test_r2_um_unico_digito_retorna_o_mesmo_caractere():
    # Fronteira: inversão de string de tamanho 1 é ela mesma.
    assert solve("7") == "7"


def test_r1_uma_unica_letra_minuscula_vira_maiuscula():
    # Fronteira: uma única letra tem seu caso invertido.
    assert solve("a") == "A"


def test_r1_uma_unica_letra_maiuscula_vira_minuscula():
    # Fronteira: uma única letra tem seu caso invertido.
    assert solve("Z") == "z"


def test_r1_letra_unica_entre_nao_letras_inverte_so_a_letra():
    # Fronteira: apenas uma letra entre não-letras.
    assert solve("1a2") == "1A2"
