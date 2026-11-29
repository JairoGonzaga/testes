import pytest
from alvo import get_closest_vowel


# R1 — Encontrar a vogal mais próxima, pela direita, que esteja entre duas consoantes.
# Vogais no início ou no fim da palavra não contam.
# Retorna string vazia se nenhuma vogal satisfizer a condição.
# Diferencia maiúsculas de minúsculas.


# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_yogurt_retorna_u():
    # "yogurt": a vogal 'u' está entre 'g' e 'r' (consoantes)
    assert get_closest_vowel("yogurt") == "u"


def test_r1_exemplo_full_maiuscula_retorna_U():
    # "FULL": 'U' está entre 'F' e 'L' (consoantes); preserva a caixa
    assert get_closest_vowel("FULL") == "U"


def test_r1_exemplo_quick_retorna_vazio():
    # "quick": a única vogal interna 'u' é seguida de 'i' (vogal), não de consoante à direita
    assert get_closest_vowel("quick") == ""


def test_r1_exemplo_ab_retorna_vazio():
    # "ab": não há vogal entre duas consoantes
    assert get_closest_vowel("ab") == ""


# --- Fronteiras: vogais no início e no fim não contam (R1) ---

def test_r1_vogal_inicial_nao_conta():
    # 'a' está no início e não pode ser selecionada
    assert get_closest_vowel("apple") == ""


def test_r1_vogal_final_nao_conta():
    # 'e' está no fim e não pode ser selecionada
    assert get_closest_vowel("bake") == "a"


def test_r1_vogal_unica_no_meio_entre_consoantes():
    # 'e' no meio, entre 'b' e 'n' (consoantes)
    assert get_closest_vowel("ben") == "e"


def test_r1_palavra_so_com_vogais_retorna_vazio():
    # Todas as vogais estão nas bordas ou não há consoantes que as cerquem
    assert get_closest_vowel("aeiou") == ""


def test_r1_palavra_de_uma_letra_retorna_vazio():
    assert get_closest_vowel("a") == ""
    assert get_closest_vowel("b") == ""


def test_r1_palavra_vazia_retorna_vazio():
    assert get_closest_vowel("") == ""


def test_r1_tres_letras_vogal_no_meio_entre_consoantes():
    # Menor palavra onde a vogal interna fica entre consoantes
    assert get_closest_vowel("bcd") == ""
    assert get_closest_vowel("bad") == "a"


# --- Seleção da vogal mais à direita (R1, "closest from the right") ---

def test_r1_seleciona_vogal_mais_a_direita_entre_candidatas():
    # Duas vogais candidatas ('o' e 'e'); deve retornar a mais à direita ('e')
    assert get_closest_vowel("protest") == "e"


def test_r1_vogal_entre_consoantes_com_vogal_inicial_ignorada():
    # 'a' inicial não conta; 'e' no meio, entre consoantes, é retornada
    assert get_closest_vowel("abcde") == ""  # 'e' é final, não conta
    assert get_closest_vowel("aberto") == "e"


# --- Sensibilidade a maiúsculas/minúsculas (R1) ---

def test_r1_caixa_preservada_no_retorno_minuscula():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_caixa_preservada_no_retorno_maiuscula():
    assert get_closest_vowel("YOGURT") == "U"


def test_r1_caixa_mista_retorna_vogal_com_caixa_original():
    # 'U' maiúsculo entre 'G' e 'R' consoantes
    assert get_closest_vowel("YOGURt") == "U"


def test_r1_vogal_maiuscula_entre_consoantes_minusculas():
    assert get_closest_vowel("bUd") == "U"


# --- Todas as vogais (a, e, i, o, u) são reconhecidas (R1) ---

@pytest.mark.parametrize("palavra, esperado", [
    ("bad", "a"),
    ("ben", "e"),
    ("bid", "i"),
    ("bod", "o"),
    ("bud", "u"),
])
def test_r1_cada_vogal_reconhecida_entre_consoantes(palavra, esperado):
    assert get_closest_vowel(palavra) == esperado


@pytest.mark.parametrize("palavra, esperado", [
    ("BAD", "A"),
    ("BEN", "E"),
    ("BID", "I"),
    ("BOD", "O"),
    ("BUD", "U"),
])
def test_r1_cada_vogal_maiuscula_reconhecida_entre_consoantes(palavra, esperado):
    assert get_closest_vowel(palavra) == esperado


# --- Consoantes que não são vogais não são retornadas (R1) ---

def test_r1_palavra_sem_vogais_retorna_vazio():
    assert get_closest_vowel("bcdfg") == ""


# --- Vogal entre consoantes na direita tem prioridade (R1) ---

def test_r1_mais_a_direita_mesmo_com_vogal_anterior_valida():
    # Entre duas vogais válidas, retorna a mais à direita
    assert get_closest_vowel("aobuc") == "u"
