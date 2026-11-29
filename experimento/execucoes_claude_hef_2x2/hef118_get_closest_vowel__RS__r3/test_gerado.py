import pytest
from alvo import get_closest_vowel


# ---------------------------------------------------------------------------
# R1 — Encontrar a vogal mais próxima, da direita para a esquerda, que esteja
# entre duas consoantes. Vogais no início e no fim não contam. Retorna "" se
# nenhuma vogal satisfizer a condição. Sensível a maiúsculas/minúsculas.
# ---------------------------------------------------------------------------

# --- Exemplos da docstring (valores de referência) ---

def test_r1_exemplo_docstring_yogurt_retorna_u():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_exemplo_docstring_full_maiuscula_retorna_U():
    assert get_closest_vowel("FULL") == "U"


def test_r1_exemplo_docstring_quick_retorna_vazio():
    assert get_closest_vowel("quick") == ""


def test_r1_exemplo_docstring_ab_retorna_vazio():
    assert get_closest_vowel("ab") == ""


# --- Caminho: len(word) < 3 (limite inferior do if) ---

def test_r1_comprimento_0_retorna_vazio():
    assert get_closest_vowel("") == ""


def test_r1_comprimento_1_consoante_retorna_vazio():
    assert get_closest_vowel("b") == ""


def test_r1_comprimento_1_vogal_retorna_vazio():
    assert get_closest_vowel("a") == ""


def test_r1_comprimento_2_consoante_consoante_retorna_vazio():
    assert get_closest_vowel("bc") == ""


def test_r1_comprimento_2_vogal_consoante_retorna_vazio():
    assert get_closest_vowel("ab") == ""


def test_r1_comprimento_2_consoante_vogal_retorna_vazio():
    assert get_closest_vowel("ba") == ""


def test_r1_comprimento_2_vogal_vogal_retorna_vazio():
    assert get_closest_vowel("ae") == ""


# --- Limite de comprimento 3 (menor entrada que pode produzir resultado) ---

def test_r1_comprimento_3_consoante_vogal_consoante_retorna_vogal():
    assert get_closest_vowel("bab") == "a"


def test_r1_comprimento_3_consoante_vogal_consoante_maiuscula_retorna_vogal():
    assert get_closest_vowel("BAB") == "A"


def test_r1_comprimento_3_vogal_consoante_consoante_retorna_vazio():
    assert get_closest_vowel("abc") == ""


def test_r1_comprimento_3_consoante_consoante_vogal_retorna_vazio():
    assert get_closest_vowel("bca") == ""


def test_r1_comprimento_3_tres_vogais_retorna_vazio():
    assert get_closest_vowel("aei") == ""


def test_r1_comprimento_3_tres_consoantes_retorna_vazio():
    assert get_closest_vowel("bcd") == ""


# --- Laço: range(len(word)-2, 0, -1) — índices extremos ---

def test_r1_vogal_no_indice_1_com_consoantes_nos_lados_retorna_vogal():
    # len=3, índice 1 é o último índice avaliado pelo laço
    assert get_closest_vowel("xax") == "a"


def test_r1_vogal_na_ultima_posicao_nao_conta():
    # Vogal final não é considerada (índice len-1 fica fora do laço)
    assert get_closest_vowel("bcdea") == ""


def test_r1_vogal_na_primeira_posicao_nao_conta():
    # Vogal inicial não é considerada (índice 0 fica fora do laço)
    assert get_closest_vowel("abcd") == ""


def test_r1_vogal_no_penultimo_indice_nao_conta_se_seguida_de_vogal_ou_final():
    # penúltimo índice: word[i+1] é a última letra; se for vogal, não conta
    assert get_closest_vowel("bcdae") == ""


def test_r1_vogal_no_penultimo_indice_com_consoante_final_conta():
    # índice len-2 é avaliado; vizinhos são consoantes
    assert get_closest_vowel("bcdab") == "a"


def test_r1_vogal_no_segundo_indice_com_consoantes_conta():
    # índice 1 com vizinhos consoantes e índice 0 consoante
    assert get_closest_vowel("bab") == "a"


# --- Condição: word[i] in vowels (True e False) ---

def test_r1_consoante_entre_consoantes_nao_e_vogal_retorna_vazio():
    assert get_closest_vowel("bcd") == ""


def test_r1_consoante_maiuscula_entre_consoantes_retorna_vazio():
    assert get_closest_vowel("BCD") == ""


def test_r1_todas_as_vogais_minusculas_reconhecidas_em_contexto_consoante():
    for v in ["a", "e", "i", "o", "u"]:
        assert get_closest_vowel("b" + v + "b") == v


def test_r1_todas_as_vogais_maiusculas_reconhecidas_em_contexto_consoante():
    for v in ["A", "E", "I", "O", "U"]:
        assert get_closest_vowel("B" + v + "B") == v


# --- Condição: (word[i+1] not in vowels) and (word[i-1] not in vowels) ---

def test_r1_vogal_com_vogal_a_direita_nao_conta():
    # word[i+1] é vogal -> condição falsa
    assert get_closest_vowel("bbab") == ""


def test_r1_vogal_com_vogal_a_esquerda_nao_conta():
    # word[i-1] é vogal -> condição falsa
    assert get_closest_vowel("babb") == ""


def test_r1_vogal_com_vogais_dos_dois_lados_nao_conta():
    assert get_closest_vowel("baeb") == ""


def test_r1_vogal_com_consoante_dos_dois_lados_conta():
    assert get_closest_vowel("xbaxb") == "a"


def test_r1_vogal_entre_consoantes_com_vogal_mais_a_direita_pula_para_consoante_valida():
    # "yogurt": u está entre r e r (consoantes) -> u (vogal mais à direita válida)
    assert get_closest_vowel("yogurt") == "u"


def test_r1_vogal_mais_a_direita_invalida_busca_proxima_valida():
    # "aeb" cenário: vogais adjacentes à esquerda; "bab" pattern no meio
    assert get_closest_vowel("bobe") == "o"


# --- Ordem de busca: da direita para a esquerda, retorna a primeira encontrada ---

def test_r1_retorna_vogal_mais_a_direita_quando_ha_varias_validas():
    assert get_closest_vowel("bababa") == "a"  # mais à direita entre candidatos válidos
    # índices válidos: 1,3 ; retorna o de índice 3 ('a')


def test_r1_retorna_vogal_mais_a_direita_distinta():
    assert get_closest_vowel("bebobu") == "o"


def test_r1_ignora_vogal_direita_invalida_e_retorna_esquerda_valida():
    # 'u' no fim não conta; 'o' em 'xoxu' tem consoantes dos dois lados
    assert get_closest_vowel("xoxu") == "o"


# --- Sensibilidade a maiúsculas/minúsculas ---

def test_r1_case_sensitive_maiuscula_no_meio_retorna_maiuscula():
    assert get_closest_vowel("bUb") == "U"


def test_r1_case_sensitive_mistura_retorna_caractere_exato():
    assert get_closest_vowel("FuLL") == "u"


def test_r1_case_sensitive_vogal_minuscula_nao_confunde_com_maiuscula():
    assert get_closest_vowel("BaB") == "a"


def test_r1_consoante_maiuscula_nao_e_vogal_mesmo_com_vizinhos():
    assert get_closest_vowel("BCDB") == ""


# --- Entradas de caracteres não cobertos pelo conjunto de vogais ---

def test_r1_letra_y_nao_e_vogal_retorna_vazio():
    assert get_closest_vowel("byb") == ""


def test_r1_letra_y_maiuscula_nao_e_vogal_retorna_vazio():
    assert get_closest_vowel("BYB") == ""


# --- Conjunto de vogais: 'O' e 'I' presentes; 'U' presente ---

def test_r1_vogal_O_maiuscula_reconhecida():
    assert get_closest_vowel("BOB") == "O"


def test_r1_vogal_I_maiuscula_reconhecida():
    assert get_closest_vowel("BIB") == "I"


def test_r1_vogal_U_maiuscula_reconhecida():
    assert get_closest_vowel("BUB") == "U"


def test_r1_vogal_E_maiuscula_reconhecida():
    assert get_closest_vowel("BEB") == "E"


def test_r1_vogal_A_maiuscula_reconhecida():
    assert get_closest_vowel("BAB") == "A"


# --- Palavras longas / cenários compostos ---

def test_r1_palavra_longa_sem_vogal_valida_retorna_vazio():
    assert get_closest_vowel("strengths") == ""


def test_r1_palavra_longa_com_vogal_valida_no_meio():
    assert get_closest_vowel("programmer") == "a"


def test_r1_palavra_com_vogais_consecutivas_no_fim_retorna_vazio():
    assert get_closest_vowel("bcdeeeee") == ""


def test_r1_palavra_toda_vogal_retorna_vazio():
    assert get_closest_vowel("aeiouAEIOU") == ""


def test_r1_palavra_alternada_retorna_vogal_mais_a_direita_valida():
    assert get_closest_vowel("bababa") == "a"
