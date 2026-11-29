import pytest
from alvo import solve


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_somente_digitos_inverte_string():
    assert solve("1234") == "4321"


def test_r1_exemplo_letras_minusculas_viram_maiusculas():
    assert solve("ab") == "AB"


def test_r1_exemplo_misto_com_simbolos_preserva_nao_letras():
    assert solve("#a@C") == "#A@c"


# ---------------------------------------------------------------------------
# R1 - Troca de caixa (swapcase) para letras
# ---------------------------------------------------------------------------

def test_r1_letra_minuscula_vira_maiuscula():
    assert solve("a") == "A"


def test_r1_letra_maiuscula_vira_minuscula():
    assert solve("A") == "a"


def test_r1_todas_minusculas_viram_maiusculas():
    assert solve("hello") == "HELLO"


def test_r1_todas_maiusculas_viram_minusculas():
    assert solve("WORLD") == "world"


def test_r1_mistura_de_caixas_inverte_cada_letra():
    assert solve("aBcD") == "AbCd"


def test_r1_letras_com_acento_sao_trocadas():
    assert solve("é") == "É"
    assert solve("Ç") == "ç"


def test_r1_letras_nao_latinas_sao_trocadas():
    assert solve("ß") == "SS"  # swapcase de 'ß' gera 'SS' no comportamento atual


# ---------------------------------------------------------------------------
# R1 - Caracteres que não são letras são preservados
# ---------------------------------------------------------------------------

def test_r1_digitos_sao_preservados_quando_ha_letra():
    assert solve("a1b2") == "A1B2"


def test_r1_simbolos_sao_preservados_quando_ha_letra():
    assert solve("!a?") == "!A?"


def test_r1_espacos_sao_preservados_quando_ha_letra():
    assert solve("a b") == "A B"


def test_r1_pontuacao_e_espacos_preservados_com_letras():
    assert solve("Ola, Mundo!") == "oLA, mUNDO!"


# ---------------------------------------------------------------------------
# R2 - Sem letras: a string inteira é invertida
# ---------------------------------------------------------------------------

def test_r2_somente_digitos_inverte_string():
    assert solve("12345") == "54321"


def test_r2_somente_simbolos_inverte_string():
    assert solve("#@!") == "!@#"


def test_r2_somente_espacos_inverte_string():
    assert solve("   ") == "   "


def test_r2_digitos_e_simbolos_invertidos():
    assert solve("1#2@3") == "3@2#1"


def test_r2_palindromo_sem_letras_permanece_igual():
    assert solve("12321") == "12321"


# ---------------------------------------------------------------------------
# R2 - Limites: string vazia e um único caractere
# ---------------------------------------------------------------------------

def test_r2_string_vazia_retorna_vazia():
    assert solve("") == ""


def test_r2_um_digito_retorna_o_mesmo_caractere():
    assert solve("7") == "7"


def test_r2_um_simbolo_retorna_o_mesmo_caractere():
    assert solve("#") == "#"


def test_r2_um_espaco_retorna_o_mesmo_caractere():
    assert solve(" ") == " "


# ---------------------------------------------------------------------------
# Limites do laço/condição: uma letra no início, meio ou fim
# ---------------------------------------------------------------------------

def test_r1_letra_na_primeira_posicao_com_resto_nao_alfabetico():
    assert solve("a12") == "A12"


def test_r1_letra_na_ultima_posicao_com_resto_nao_alfabetico():
    assert solve("12a") == "12A"


def test_r1_letra_no_meio_com_resto_nao_alfabetico():
    assert solve("1a2") == "1A2"


def test_r1_uma_unica_letra_entre_simbolos_nao_inverte_string():
    # Presença de ao menos uma letra desativa a inversão.
    assert solve("#a#") == "#A#"


def test_r1_letra_unica_com_outros_caracteres_nao_inverte():
    assert solve("ab1") == "AB1"


# ---------------------------------------------------------------------------
# Entradas com caracteres Unicode não alfabéticos e numéricos
# ---------------------------------------------------------------------------

def test_r2_caracteres_unicode_nao_alfabeticos_sao_tratados_como_sem_letra():
    # '²' é numérico mas não alfabético (isalpha() == False)
    assert solve("²³") == "³²"


def test_r1_emoji_e_preservado_quando_ha_letra():
    assert solve("a😀") == "A😀"


# ---------------------------------------------------------------------------
# Comprimento e tipo do resultado
# ---------------------------------------------------------------------------

def test_r1_comprimento_do_resultado_igual_ao_da_entrada():
    entrada = "aB1#c D!"
    assert len(solve(entrada)) == len(entrada)


def test_r2_comprimento_do_resultado_igual_ao_da_entrada_sem_letras():
    entrada = "12 #3"
    assert len(solve(entrada)) == len(entrada)


def test_r1_retorno_e_string():
    assert isinstance(solve("abc"), str)


def test_r2_retorno_e_string_sem_letras():
    assert isinstance(solve("123"), str)


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: erro de tipo)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        solve(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        solve(123)


