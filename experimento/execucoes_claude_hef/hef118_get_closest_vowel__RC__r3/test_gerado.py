import pytest
from alvo import get_closest_vowel


# ---------------------------------------------------------------------------
# R1 — Encontrar a vogal mais próxima, pela direita, que esteja entre duas
#      consoantes. Vogais no início e no fim da palavra não contam.
#      Retorna "" se não houver nenhuma vogal que satisfaça a condição.
# ---------------------------------------------------------------------------

# Exemplos literais da docstring
def test_r1_exemplo_yogurt_retorna_u():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_exemplo_full_maiuscula_retorna_U():
    assert get_closest_vowel("FULL") == "U"


def test_r1_exemplo_quick_retorna_vazio():
    assert get_closest_vowel("quick") == ""


def test_r1_exemplo_ab_retorna_vazio():
    assert get_closest_vowel("ab") == ""


# Caminho: len(word) < 3 -> retorno imediato ""
def test_r1_palavra_vazia_retorna_vazio():
    assert get_closest_vowel("") == ""


def test_r1_uma_letra_consoante_retorna_vazio():
    assert get_closest_vowel("b") == ""


def test_r1_uma_letra_vogal_retorna_vazio():
    assert get_closest_vowel("a") == ""


def test_r1_duas_letras_retorna_vazio():
    assert get_closest_vowel("ba") == ""


# Limite de len(word) == 3 (primeiro tamanho que entra no laço)
def test_r1_tamanho_3_consoante_vogal_consoante_retorna_vogal():
    assert get_closest_vowel("bab") == "a"


def test_r1_tamanho_3_todas_consoantes_retorna_vazio():
    assert get_closest_vowel("bcd") == ""


def test_r1_tamanho_3_vogal_nas_pontas_retorna_vazio():
    assert get_closest_vowel("aba") == ""


def test_r1_tamanho_3_vogal_inicio_consoante_vogal_retorna_vazio():
    # índice 1 é consoante; laço só testa índice 1 (range(1,0,-1)) -> nada
    assert get_closest_vowel("abc") == ""


def test_r1_tamanho_3_consoante_consoante_vogal_retorna_vazio():
    # vogal na última posição não é testada (range começa em len-2)
    assert get_closest_vowel("bca") == ""


# Vogal ao lado de vogal não conta (ambos os lados precisam ser consoantes)
def test_r1_vogal_com_vogal_a_direita_nao_conta():
    # "ouch": 'u' tem 'c' à direita, mas 'o' à esquerda -> não conta; 'o' é início
    assert get_closest_vowel("ouch") == ""


def test_r1_vogal_com_vogal_a_esquerda_nao_conta():
    # "bead": 'e' tem 'a' à direita -> não; 'a' é final -> não
    assert get_closest_vowel("bead") == ""


def test_r1_vogal_com_vogal_a_direita_mas_consoante_a_esquerda_nao_conta():
    # "bbai": índice 2 'a' tem 'i' à direita -> falha
    assert get_closest_vowel("bbai") == ""


def test_r1_vogal_com_vogal_a_esquerda_mas_consoante_a_direita_nao_conta():
    # "baib": índice 2 'i' tem 'a' à esquerda -> falha; índice 1 'a' tem 'b' e 'i'
    # -> 'i' é vogal, falha
    assert get_closest_vowel("baib") == ""


# Ordem da busca: da direita para a esquerda, retorna a primeira encontrada
    # Verificação precisa abaixo:


def test_r1_duas_candidatas_retorna_a_mais_direita():
    # "lbedbo": índice 4 'b'? -> ajuste: usamos palavra clara
    # "xaxexa": 'e'(3) entre x e x; 'a'(1) entre x e x; 'a' final não conta
    assert get_closest_vowel("xaxexa") == "e"


def test_r1_duas_candidatas_ambas_validas_escolhe_direita_maiuscula():
    # "PaRaGoN" não serve; uso "BaTaTO" -> 'a'(3) entre T e T; 'a'(1) entre B e T
    assert get_closest_vowel("BaTaTo") == "a"


# Caso de limite no índice 1 (primeiro índice válido do laço)
def test_r1_vogal_no_indice_1_e_encontrada():
    assert get_closest_vowel("bab") == "a"


def test_r1_vogal_no_indice_1_com_palavra_mais_longa():
    assert get_closest_vowel("bacd") == "a"


# Limite superior do laço: índice len-2 é testado, índice len-1 não
def test_r1_vogal_no_penultimo_indice_e_encontrada():
    assert get_closest_vowel("bcab") == "a"


def test_r1_vogal_no_ultimo_indice_nao_conta():
    assert get_closest_vowel("bcba") == ""


# Vogais maiúsculas e minúsculas (case sensitive no conjunto de vogais)
def test_r1_vogal_maiuscula_no_meio_e_reconhecida():
    assert get_closest_vowel("bAb") == "A"


def test_r1_vogal_maiuscula_u_no_meio():
    assert get_closest_vowel("FULL") == "U"


def test_r1_misto_maiuscula_consoante_minuscula_vogal_nao_reconhecida_conforme_codigo():
    # 'A' é vogal, 'b' e 'c' consoantes; ok
    assert get_closest_vowel("bAc") == "A"


def test_r1_letra_E_maiuscula_reconhecida():
    assert get_closest_vowel("xEx") == "E"


def test_r1_letra_O_maiuscula_reconhecida():
    assert get_closest_vowel("xOx") == "O"


def test_r1_letra_I_maiuscula_reconhecida():
    assert get_closest_vowel("xIx") == "I"


def test_r1_letra_U_maiuscula_reconhecida():
    assert get_closest_vowel("xUx") == "U"


def test_r1_letra_Y_nao_e_vogal():
    # 'y' não está no conjunto de vogais -> consoante
    assert get_closest_vowel("yay") == "a"


def test_r1_letra_y_como_consoante_entre_vogais_nao_serve_como_vogal():
    assert get_closest_vowel("xyx") == ""


def test_r1_minuscula_a_e_maiuscula_A_sao_distintas_no_retorno():
    assert get_closest_vowel("xax") == "a"
    assert get_closest_vowel("xAx") == "A"


# Palavras reais de vários tamanhos




def test_r1_palavra_com_vogal_valida_perto_do_fim():
    assert get_closest_vowel("strong") == "o"


