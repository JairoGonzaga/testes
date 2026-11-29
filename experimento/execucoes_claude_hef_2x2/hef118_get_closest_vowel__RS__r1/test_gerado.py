import pytest
from alvo import get_closest_vowel


# ---------------------------------------------------------------------------
# R1 — Encontrar a vogal mais próxima, pela direita, situada entre duas
#      consoantes; vogais no início e no fim não contam; retorno "" se nada
#      for encontrado; sensível a maiúsculas/minúsculas.
# ---------------------------------------------------------------------------

# Exemplos da docstring (R1)

def test_r1_exemplo_yogurt_retorna_u():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_exemplo_full_maiuscula_retorna_U():
    assert get_closest_vowel("FULL") == "U"


def test_r1_exemplo_quick_retorna_vazio():
    assert get_closest_vowel("quick") == ""


def test_r1_exemplo_ab_retorna_vazio():
    assert get_closest_vowel("ab") == ""


# Guarda de tamanho: if len(word) < 3  (valores-limite 0, 1, 2, 3)

def test_r1_guarda_tamanho_string_vazia_retorna_vazio():
    # len == 0 (< 3)
    assert get_closest_vowel("") == ""


def test_r1_guarda_tamanho_um_caractere_retorna_vazio():
    # len == 1 (< 3)
    assert get_closest_vowel("a") == ""


def test_r1_guarda_tamanho_dois_caracteres_consoantes_retorna_vazio():
    # len == 2 (< 3)
    assert get_closest_vowel("bc") == ""


def test_r1_guarda_tamanho_dois_caracteres_vogais_retorna_vazio():
    # len == 2 (< 3)
    assert get_closest_vowel("ae") == ""


def test_r1_guarda_tamanho_tres_caracteres_consoante_vogal_consoante_retorna_vogal():
    # len == 3 (limite: não é < 3, então o laço é executado)
    assert get_closest_vowel("bab") == "a"


def test_r1_guarda_tamanho_tres_caracteres_sem_vogal_interna_retorna_vazio():
    # len == 3, vogal apenas nas extremidades não conta
    assert get_closest_vowel("aba") == ""


# Vogais nas extremidades não contam (laço vai de len-2 até 1)

def test_r1_vogal_inicial_nao_conta():
    # 'a' está na posição 0; não deve ser retornada
    assert get_closest_vowel("abc") == ""


def test_r1_vogal_final_nao_conta():
    # 'a' está na última posição; não deve ser retornada
    assert get_closest_vowel("bca") == ""


def test_r1_vogal_na_penultima_posicao_com_consoante_final_nao_conta_sem_consoante_anterior():
    # 'u' na posição 1 de "auz": vizinho esquerdo 'a' é vogal -> não retorna
    assert get_closest_vowel("auz") == ""


def test_r1_vogal_nas_extremidades_multiplas_sem_interna_retorna_vazio():
    assert get_closest_vowel("aeiou") == ""


# Vogal deve estar entre duas consoantes (cada lado da condição)

def test_r1_vogal_entre_consoantes_retorna_vogal():
    assert get_closest_vowel("bob") == "o"


def test_r1_vogal_com_vizinho_esquerdo_vogal_nao_retorna():
    # 'e' em "aeb": vizinho esquerdo 'a' é vogal
    assert get_closest_vowel("xaeb") == ""


def test_r1_vogal_com_vizinho_direito_vogal_nao_retorna():
    # 'a' em "bae": vizinho direito 'e' é vogal
    assert get_closest_vowel("xbae") == ""


def test_r1_vogal_com_ambos_vizinhos_vogais_nao_retorna():
    # 'e' com 'a' e 'i' ao lado
    assert get_closest_vowel("xaeix") == ""


# Ordem da busca: da direita para a esquerda (retorna a mais próxima pela direita)

def test_r1_retorna_vogal_mais_a_direita_quando_ha_varias_candidatas():
    # "yogurt": candidatas 'o' (pos 1) e 'u' (pos 3); retorna 'u'
    assert get_closest_vowel("yogurt") == "u"


def test_r1_retorna_primeira_candidata_encontrada_pela_direita():
    # "abcdefg": 'a' no início não conta; sem candidatas válidas além disso
    assert get_closest_vowel("bacadea") == "e"


def test_r1_ignora_vogal_direita_invalida_e_retorna_anterior_valida():
    # "bacb": 'a' em pos 1 e 3? "bacb": pos1='a' entre 'b' e 'c' -> válida
    assert get_closest_vowel("bacb") == "a"


def test_r1_pula_vogal_invalida_a_direita_e_retorna_valida_a_esquerda():
    # "bobea": 'e' na pos 3 tem vizinho 'b' esquerda e 'a' direita (vogal) -> inválida
    # 'o' na pos 1 entre 'b' e 'b' -> válida
    assert get_closest_vowel("bobea") == "o"


# Sensibilidade a maiúsculas/minúsculas (case sensitive)

def test_r1_maiuscula_entre_consoantes_minusculas_retorna_maiuscula():
    assert get_closest_vowel("bOb") == "O"


def test_r1_minuscula_entre_consoantes_maiusculas_retorna_minuscula():
    assert get_closest_vowel("BoB") == "o"


def test_r1_vogais_maiusculas_sao_reconhecidas_como_vogais_vizinhas():
    # 'A' é vogal: 'E' com vizinho esquerdo 'A' não é válida
    assert get_closest_vowel("xAEb") == ""


def test_r1_consoante_maiuscula_com_vogal_minuscula_retorna_vogal():
    assert get_closest_vowel("BaC") == "a"


# Conjunto de vogais: 'a','e','i','o','u','A','E','O','U','I'

@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_vogais_minusculas_reconhecidas(vogal):
    assert get_closest_vowel(f"b{vogal}b") == vogal


@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_vogais_maiusculas_reconhecidas(vogal):
    # 'I' e 'O' também presentes no conjunto
    assert get_closest_vowel(f"b{vogal}b") == vogal


def test_r1_vogal_y_nao_e_considerada_vogal():
    # 'y' é tratado como consoante: "ayb" -> 'y' não é vogal, nada a retornar
    assert get_closest_vowel("bcy") == ""
    assert get_closest_vowel("bya") == ""
    assert get_closest_vowel("xyz") == ""


def test_r1_consoante_entre_vogais_nao_e_retornada():
    # 'b' não é vogal, mesmo com vogais vizinhas
    assert get_closest_vowel("aba") == ""


# Retorno vazio quando não há vogal válida

def test_r1_palavra_somente_consoantes_retorna_vazio():
    assert get_closest_vowel("bcdfg") == ""


def test_r1_palavra_somente_vogais_retorna_vazio():
    assert get_closest_vowel("aeiou") == ""


def test_r1_palavra_com_vogais_todas_adjacentes_retorna_vazio():
    assert get_closest_vowel("bcaeib") == ""


# Entradas com comprimentos maiores e casos mistos

def test_r1_palavra_longa_com_vogal_valida_retorna_mais_a_direita():
    assert get_closest_vowel("strengthsoa") == ""
    assert get_closest_vowel("abcdefghijklmnopqrstuvwxyzeix") == ""


def test_r1_palavra_longa_com_multiplas_vogais_validas():
    # "programming": 'a' entre 'r' e 'm'
    assert get_closest_vowel("programming") == "a"


def test_r1_palavra_mista_maiusculas_minusculas():
    assert get_closest_vowel("PyThOn") == "O"
