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
# R1 — Caminho com letras (flg == 1): swapcase aplicado às letras
# ---------------------------------------------------------------------------

def test_r1_somente_uma_letra_minuscula():
    assert solve("a") == "A"


def test_r1_somente_uma_letra_maiuscula():
    assert solve("A") == "a"


def test_r1_letras_maiusculas_viram_minusculas():
    assert solve("HELLO") == "hello"


def test_r1_letras_minusculas_viram_maiusculas():
    assert solve("world") == "WORLD"


def test_r1_mistura_maiusculas_e_minusculas():
    assert solve("aBcDeF") == "AbCdEf"


def test_r1_nao_inverte_ordem_quando_ha_letras():
    # Com letras, a ordem dos caracteres é preservada
    assert solve("ab1") == "AB1"
    assert solve("1ab") == "1AB"


def test_r1_caracteres_nao_alfabeticos_permanecem_inalterados():
    assert solve("#@!") == "!@#"  # sem letras: inverte (caminho R2)


def test_r1_caracteres_nao_alfabeticos_preservados_com_letra():
    assert solve("#@!a") == "#@!A"


def test_r1_letra_no_inicio():
    assert solve("a123") == "A123"


def test_r1_letra_no_fim():
    assert solve("123a") == "123A"


def test_r1_letra_no_meio():
    assert solve("12a34") == "12A34"


def test_r1_multiplas_letras_intercaladas_com_digitos():
    assert solve("a1b2c3") == "A1B2C3"


def test_r1_espacos_preservados_com_letras():
    assert solve("a b c") == "A B C"


def test_r1_string_com_pontuacao_e_letras():
    assert solve("Hello, World!") == "hELLO, wORLD!"


# ---------------------------------------------------------------------------
# R1/R2 — Limites de caracteres alfabéticos (isalpha)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_letra_a_minuscula():
    assert solve("a") == "A"


def test_r1_limite_superior_letra_z_minuscula():
    assert solve("z") == "Z"


def test_r1_limite_inferior_letra_A_maiuscula():
    assert solve("A") == "a"


def test_r1_limite_superior_letra_Z_maiuscula():
    assert solve("Z") == "z"


def test_r1_caractere_logo_abaixo_de_A_nao_e_letra():
    # '@' (0x40) está imediatamente antes de 'A' (0x41): não é letra
    assert solve("@") == "@"


def test_r1_caractere_logo_acima_de_Z_nao_e_letra():
    # '[' (0x5B) está imediatamente após 'Z' (0x5A): não é letra
    assert solve("[") == "["


def test_r1_caractere_logo_abaixo_de_a_nao_e_letra():
    # '`' (0x60) está imediatamente antes de 'a' (0x61): não é letra
    assert solve("`") == "`"


def test_r1_caractere_logo_acima_de_z_nao_e_letra():
    # '{' (0x7B) está imediatamente após 'z' (0x7A): não é letra
    assert solve("{") == "{"


def test_r1_limites_nao_letra_com_letra_presente():
    assert solve("@[`{a") == "@[`{A"


# ---------------------------------------------------------------------------
# R1 — Letras Unicode (isalpha é True para não-ASCII)
# ---------------------------------------------------------------------------

def test_r1_letra_acentuada_minuscula_vira_maiuscula():
    assert solve("é") == "É"


def test_r1_letra_acentuada_maiuscula_vira_minuscula():
    assert solve("É") == "é"


def test_r1_cedilha_e_tilde():
    assert solve("çã") == "ÇÃ"


def test_r1_mistura_ascii_e_unicode_com_letras():
    assert solve("aé1") == "AÉ1"


# ---------------------------------------------------------------------------
# R2 — Sem letras (flg == 0): inverte a string
# ---------------------------------------------------------------------------

def test_r2_somente_digitos_inverte():
    assert solve("1234") == "4321"


def test_r2_somente_simbolos_inverte():
    assert solve("#@!") == "!@#"


def test_r2_um_unico_caractere_nao_letra_permanece():
    assert solve("1") == "1"


def test_r2_espacos_invertidos():
    assert solve("   ") == "   "


def test_r2_mistura_digitos_e_simbolos_inverte():
    assert solve("1#2@3") == "3@2#1"


def test_r2_palindromo_sem_letras_permanece_igual():
    assert solve("121") == "121"


def test_r2_digitos_com_espacos_inverte():
    assert solve("1 2 3") == "3 2 1"


# ---------------------------------------------------------------------------
# Caminhos de borda — string vazia
# ---------------------------------------------------------------------------

def test_r2_string_vazia_retorna_vazia():
    # Sem caracteres: flg == 0, s[0::-1] == ""
    assert solve("") == ""


# ---------------------------------------------------------------------------
# Não-regressão de imutabilidade da entrada
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_e_modificada():
    entrada = "aBc"
    solve(entrada)
    assert entrada == "aBc"


def test_r2_entrada_nao_e_modificada_sem_letras():
    entrada = "123"
    solve(entrada)
    assert entrada == "123"


# ---------------------------------------------------------------------------
# Entradas inválidas — comportamento atual
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        solve(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        solve(123)


def test_r1_entrada_lista_levanta_attribute_error():
    # list(s) funciona, mas i.isalpha() não existe para não-str usados como caracteres
    with pytest.raises(AttributeError):
        solve([1, 2, 3])


