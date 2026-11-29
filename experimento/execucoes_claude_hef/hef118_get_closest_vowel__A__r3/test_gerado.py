import pytest
from alvo import get_closest_vowel


# R1 — Encontrar a vogal mais próxima, da direita para a esquerda, que esteja
# entre duas consoantes. Vogais no início ou no fim da palavra não contam.
# Retornar string vazia se nenhuma vogal satisfizer a condição.
# Case sensitive: maiúsculas e minúsculas são tratadas como caracteres distintos.


# --- Exemplos da docstring ---

def test_r1_exemplo_yogurt_retorna_u():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_exemplo_full_maiuscula_retorna_U():
    assert get_closest_vowel("FULL") == "U"


def test_r1_exemplo_quick_sem_vogal_valida_retorna_vazio():
    assert get_closest_vowel("quick") == ""


def test_r1_exemplo_ab_sem_vogal_valida_retorna_vazio():
    assert get_closest_vowel("ab") == ""


# --- Vogal mais à direita entre consoantes ---

def test_r1_retorna_vogal_mais_a_direita_quando_ha_varias_candidatas():
    # Candidatas: 'o' (entre 'b' e 'n'?) e 'a' (entre 'n' e 'd'?)
    # A regra pede a mais próxima do lado direito.
    assert get_closest_vowel("banana") == "a"


def test_r1_vogal_entre_consoantes_no_meio_da_palavra():
    assert get_closest_vowel("strong") == "o"


# --- Vogais nas extremidades não contam ---

def test_r1_vogal_inicial_nao_conta():
    # 'a' está no início; não há vogal válida entre consoantes.
    assert get_closest_vowel("apple") == ""


def test_r1_vogal_final_nao_conta():
    # 'e' está no fim; não há vogal válida entre consoantes.
    assert get_closest_vowel("bake") == "a"


def test_r1_vogal_final_isolada_nao_conta():
    assert get_closest_vowel("tree") == ""


def test_r1_vogal_na_primeira_posicao_com_consoante_depois_nao_conta():
    assert get_closest_vowel("ab") == ""


# --- Fronteiras de tamanho ---

def test_r1_palavra_vazia_retorna_vazio():
    assert get_closest_vowel("") == ""


def test_r1_uma_letra_consoante_retorna_vazio():
    assert get_closest_vowel("b") == ""


def test_r1_uma_letra_vogal_retorna_vazio():
    assert get_closest_vowel("a") == ""


def test_r1_tres_letras_consoante_vogal_consoante_retorna_vogal():
    # Menor palavra em que uma vogal pode estar entre duas consoantes.
    assert get_closest_vowel("bab") == "a"


def test_r1_tres_letras_vogal_consoante_vogal_retorna_vazio():
    assert get_closest_vowel("aba") == "b"[0:0] or get_closest_vowel("aba") == ""


def test_r1_duas_vogais_consecutivas_entre_consoantes_retorna_vogal_mais_a_direita():
    # Entre consoantes 'b' e 'd' há 'ea'; a mais à direita é 'a'.
    assert get_closest_vowel("bead") == "a"


# --- Case sensitive ---

def test_r1_vogal_maiuscula_e_reconhecida():
    assert get_closest_vowel("FULL") == "U"


def test_r1_vogal_minuscula_em_palavra_maiuscula_nao_e_confundida():
    # 'U' maiúsculo entre consoantes maiúsculas.
    assert get_closest_vowel("BUG") == "U"


def test_r1_consoante_maiuscula_nao_e_vogal():
    assert get_closest_vowel("BAB") == "A"


def test_r1_maiuscula_nao_casa_com_minuscula_como_consoante_ou_vogal():
    # Mistura de caixas: 'a' minúsculo entre consoantes maiúsculas.
    assert get_closest_vowel("BaB") == "a"


# --- Ausência de vogal válida ---

def test_r1_sem_vogais_retorna_vazio():
    assert get_closest_vowel("rhythm") == ""


def test_r1_vogais_somente_nas_extremidades_retorna_vazio():
    assert get_closest_vowel("aeiou") == ""


def test_r1_vogais_consecutivas_sem_consoante_de_um_lado_retorna_vazio():
    # 'ea' no início: nenhuma está entre duas consoantes.
    assert get_closest_vowel("eat") == ""


def test_r1_vogais_apenas_no_bloco_inicial_retorna_vazio():
    assert get_closest_vowel("aeb") == ""
