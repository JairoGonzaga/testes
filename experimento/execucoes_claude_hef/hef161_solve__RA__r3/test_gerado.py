import pytest
from alvo import solve


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_somente_digitos_inverte_string():
    assert solve("1234") == "4321"


def test_r1_exemplo_todas_letras_minusculas_viram_maiusculas():
    assert solve("ab") == "AB"


def test_r1_exemplo_misto_inverte_apenas_letras():
    assert solve("#a@C") == "#A@c"


# ---------------------------------------------------------------------------
# R1 — Caminho com letras (flg = 1): swapcase aplicado a cada letra
# ---------------------------------------------------------------------------

def test_r1_letra_minuscula_unica_vira_maiuscula():
    assert solve("a") == "A"


def test_r1_letra_maiuscula_unica_vira_minuscula():
    assert solve("A") == "a"


def test_r1_todas_maiusculas_viram_minusculas():
    assert solve("HELLO") == "hello"


def test_r1_todas_minusculas_viram_maiusculas():
    assert solve("hello") == "HELLO"


def test_r1_caixa_mista_inverte_cada_letra():
    assert solve("HeLLo") == "hEllO"


def test_r1_letras_com_digitos_mantem_digitos():
    assert solve("a1b2") == "A1B2"


def test_r1_letras_com_simbolos_mantem_simbolos():
    assert solve("a!B?c") == "A!b?C"


def test_r1_letra_no_inicio_com_nao_letras_depois():
    assert solve("a123") == "A123"


def test_r1_letra_no_fim_com_nao_letras_antes():
    assert solve("123a") == "123A"


def test_r1_string_com_espacos_preserva_espacos():
    assert solve("a b C") == "A B c"


def test_r1_nao_letra_inicial_seguida_de_letra():
    assert solve("1a") == "1A"


def test_r1_letras_acentuadas_sao_trocadas_por_caixa():
    assert solve("é") == "É"
    assert solve("É") == "é"


def test_r1_letras_nao_ascii_com_swapcase():
    assert solve("ß") == "SS"


def test_r1_string_com_letras_nao_inverte_ordem():
    # Mesmo com letras, a ordem dos caracteres deve ser preservada
    assert solve("ab1") == "AB1"
    assert solve("1ab") == "1AB"


# ---------------------------------------------------------------------------
# R2 — Sem letras (flg = 0): a string inteira é invertida
# ---------------------------------------------------------------------------

def test_r2_somente_digitos_inverte_a_string():
    assert solve("1234") == "4321"


def test_r2_somente_simbolos_inverte_a_string():
    assert solve("#@!") == "!@#"


def test_r2_somente_espacos_inverte_a_string():
    assert solve("   ") == "   "


def test_r2_espaco_e_digitos_sem_letras_inverte():
    assert solve("1 2 3") == "3 2 1"


def test_r2_digito_unico_permanece_igual():
    assert solve("7") == "7"


def test_r2_simbolo_unico_permanece_igual():
    assert solve("#") == "#"


def test_r2_mistura_digitos_e_simbolos_inverte():
    assert solve("1#2@3") == "3@2#1"


def test_r2_digitos_com_quebra_de_linha_inverte():
    assert solve("12\n34") == "43\n21"


# ---------------------------------------------------------------------------
# R2 — Entrada vazia (caminho flg == 0 com s vazia)
# ---------------------------------------------------------------------------

def test_r2_string_vazia_retorna_vazia():
    assert solve("") == ""


# ---------------------------------------------------------------------------
# Valores-limite do critério de letra (isalpha) em torno de ASCII
# ---------------------------------------------------------------------------

def test_limite_caractere_anterior_a_A_nao_e_letra_inverte():
    # '@' (0x40) está logo antes de 'A' (0x41)
    assert solve("@") == "@"


def test_limite_caractere_posterior_a_Z_nao_e_letra():
    # '[' (0x5B) está logo após 'Z' (0x5A)
    assert solve("[") == "["


def test_limite_caractere_anterior_a_a_nao_e_letra():
    # '`' (0x60) está logo antes de 'a' (0x61)
    assert solve("`") == "`"


def test_limite_caractere_posterior_a_z_nao_e_letra():
    # '{' (0x7B) está logo após 'z' (0x7A)
    assert solve("{") == "{"


def test_limite_primeira_e_ultima_letra_ascii_maiuscula():
    assert solve("AZ") == "az"


def test_limite_primeira_e_ultima_letra_ascii_minuscula():
    assert solve("az") == "AZ"


def test_limite_mistura_limites_com_letra_no_meio():
    # '@' e '[' não são letras; 'a' é
    assert solve("@a[") == "@A["


# ---------------------------------------------------------------------------
# Entradas de tipo não-string: comportamento atual
# ---------------------------------------------------------------------------

def test_entrada_invalida_none_levanta_type_error():
    with pytest.raises(TypeError):
        solve(None)


def test_entrada_invalida_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        solve(123)


def test_entrada_invalida_lista_levanta_type_error():
    # list(s) funciona, mas i.isalpha() falha se o elemento não for str
    with pytest.raises(AttributeError):
        solve([1, 2, 3])
