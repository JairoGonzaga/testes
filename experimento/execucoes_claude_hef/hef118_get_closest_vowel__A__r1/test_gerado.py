import pytest

from alvo import get_closest_vowel


# R1 — Encontrar a vogal mais próxima, do lado direito, que esteja entre duas consoantes.
# Vogais no início e no fim da palavra não contam. Retorna "" se não houver vogal válida.
# Case sensitive. Vogais consideradas: a, e, i, o, u (maiúsculas e minúsculas).

# --- Exemplos da docstring ---

def test_r1_exemplo_yogurt_retorna_u():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_exemplo_full_maiuscula_retorna_U():
    assert get_closest_vowel("FULL") == "U"


def test_r1_exemplo_quick_sem_vogal_valida_retorna_vazio():
    assert get_closest_vowel("quick") == ""


def test_r1_exemplo_ab_sem_vogal_valida_retorna_vazio():
    assert get_closest_vowel("ab") == ""


# --- Escolha do lado direito: a vogal mais à direita entre consoantes é retornada ---

def test_r1_retorna_vogal_mais_a_direita_quando_ha_varias_candidatas():
    # "ayoe" tem "o" entre consoantes? "y" é consoante, "o" é cercada por "y" e "e"?
    # Aqui usamos palavra com duas vogais candidatas: "bcabdeb" -> "e" é mais à direita entre consoantes.
    assert get_closest_vowel("bcabdeb") == "e"


def test_r1_vogal_entre_consoantes_no_meio_da_palavra():
    assert get_closest_vowel("bcdfgha") == ""  # "a" está no fim, não conta
    assert get_closest_vowel("strengthe") == ""  # "e" está no fim, não conta


# --- Vogais no início e no fim não contam (fronteiras) ---

def test_r1_vogal_no_inicio_nao_conta():
    assert get_closest_vowel("abc") == ""


def test_r1_vogal_no_fim_nao_conta():
    assert get_closest_vowel("cba") == ""


def test_r1_vogal_na_primeira_posicao_ignorada_com_consoantes_depois():
    # "a" inicial não conta; "bcd" não tem vogal entre consoantes
    assert get_closest_vowel("abcd") == ""


def test_r1_vogal_na_ultima_posicao_ignorada_com_consoantes_antes():
    assert get_closest_vowel("dcba") == ""


def test_r1_vogal_interna_com_consoantes_dos_dois_lados_e_valida():
    # Fronteira: menor palavra possível com vogal interna entre consoantes
    assert get_closest_vowel("bab") == "a"


# --- Vogal precisa estar entre DUAS consoantes ---

def test_r1_vogal_adjacente_a_vogal_nao_conta():
    # "ea": "e" está no início, "a" no fim; nenhuma entre consoantes
    assert get_closest_vowel("ea") == ""


def test_r1_vogal_entre_vogal_e_consoante_nao_conta():
    # "aeb": "e" é cercada por "a" (vogal) e "b"; "a" está no início
    assert get_closest_vowel("aeb") == ""


def test_r1_vogal_entre_consoante_e_vogal_nao_conta():
    # "bea": "e" é cercada por "b" e "a" (vogal)
    assert get_closest_vowel("bea") == ""


def test_r1_sequencia_de_vogais_nao_conta_como_candidata():
    # "bauc": "a" e "u" são sequência de vogais; nenhuma tem consoantes dos dois lados
    assert get_closest_vowel("bauc") == ""


def test_r1_vogal_isolada_entre_consoantes_em_sequencia_de_vogais():
    # "bcauek": "a" tem "c" e "u" -> não; "u" tem "a" e "e" -> não; "e" tem "u" e "k" -> não
    assert get_closest_vowel("bcauek") == ""


def test_r1_vogal_entre_consoantes_apos_sequencia_de_vogais():
    # "aubcue": "c" é consoante; "u" entre "b" e "c" -> "u"? Vogal "u" cercada por "b" e "c" -> válida.
    # Mas "u" mais à direita: "u" em "cue" está entre "c" e "e" (vogal) -> não conta.
    assert get_closest_vowel("aubcue") == "u"


# --- Case sensitive (R1) ---

def test_r1_case_sensitive_vogal_maiuscula_entre_consoantes_minusculas():
    assert get_closest_vowel("bAb") == "A"


def test_r1_case_sensitive_vogal_minuscula_entre_consoantes_maiusculas():
    assert get_closest_vowel("BaB") == "a"


def test_r1_case_sensitive_consoantes_maiusculas_com_vogal_minuscula():
    assert get_closest_vowel("FULL") == "U"


# --- Palavras curtas e casos limite ---

def test_r1_string_vazia_retorna_vazio():
    assert get_closest_vowel("") == ""


def test_r1_uma_letra_retorna_vazio():
    assert get_closest_vowel("a") == ""
    assert get_closest_vowel("b") == ""


def test_r1_duas_letras_retorna_vazio():
    assert get_closest_vowel("ab") == ""
    assert get_closest_vowel("bc") == ""


def test_r1_somente_vogais_retorna_vazio():
    assert get_closest_vowel("aeiou") == ""


def test_r1_somente_consoantes_retorna_vazio():
    assert get_closest_vowel("bcdfg") == ""


# --- Entradas inválidas ---
# Nota: a regra afirma que a entrada contém apenas letras inglesas; não há
# comportamento definido para outros tipos, então não testamos entradas inválidas.
