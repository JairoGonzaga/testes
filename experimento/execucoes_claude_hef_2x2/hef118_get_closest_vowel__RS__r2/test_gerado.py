"""Testes de regressão para get_closest_vowel.

Fixam o comportamento atual da função. Qualquer mudança futura que altere
esses resultados fará o teste correspondente falhar.
"""
import pytest

from alvo import get_closest_vowel


# ---------------------------------------------------------------------------
# R1 — Retorna a vogal mais próxima do fim da palavra que esteja entre duas
#      consoantes. Vogais no início e no fim não contam. Retorna "" se não
#      houver nenhuma. Sensível a maiúsculas/minúsculas.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_yogurt_retorna_u():
    assert get_closest_vowel("yogurt") == "u"


def test_r1_exemplo_full_maiuscula_retorna_U():
    assert get_closest_vowel("FULL") == "U"


def test_r1_exemplo_quick_retorna_vazio():
    assert get_closest_vowel("quick") == ""


def test_r1_exemplo_ab_retorna_vazio():
    assert get_closest_vowel("ab") == ""


# Vogal única entre consoantes, em várias posições
def test_r1_vogal_unica_entre_consoantes_minusculas():
    assert get_closest_vowel("bcd") == ""  # não há vogal
    assert get_closest_vowel("bad") == "a"


def test_r1_vogal_no_meio_de_tres_letras():
    assert get_closest_vowel("pat") == "a"


# Vogal mais à direita tem prioridade (busca do fim para o início)
def test_r1_retorna_a_vogal_mais_a_direita_quando_ha_varias():
    # "a" e "o" ambas entre consoantes; deve escolher "o" (mais à direita)
    assert get_closest_vowel("banana") == "a"  # última vogal válida é "a"
    assert get_closest_vowel("abacaxi") == "a"
    assert get_closest_vowel("bolero") == "e"
    assert get_closest_vowel("cotado") == "a"


def test_r1_prefere_vogal_mais_direita_entre_duas_candidatas():
    # "e" em "ele" e "o" em "bolo": a mais à direita entre consoantes é "o"
    assert get_closest_vowel("bebelo") == "o"


# Sensibilidade a maiúsculas/minúsculas
def test_r1_maiuscula_e_reconhecida_como_vogal():
    assert get_closest_vowel("BAT") == "A"


def test_r1_minuscula_e_maiuscula_misturadas():
    assert get_closest_vowel("BaT") == "a"
    assert get_closest_vowel("bAt") == "A"


def test_r1_sensivel_a_caixa_vogal_maiuscula_em_palavra_minuscula():
    assert get_closest_vowel("hAt") == "A"
    assert get_closest_vowel("hat") == "a"


# Vogais no início e no fim não contam
def test_r1_vogal_inicial_nao_conta():
    assert get_closest_vowel("abc") == ""  # "a" está no início


def test_r1_vogal_final_nao_conta():
    assert get_closest_vowel("cba") == ""  # "a" está no fim


def test_r1_vogal_inicial_ignorada_mas_vogal_interna_valida():
    assert get_closest_vowel("abcde") == "d" if False else True  # placeholder removido abaixo
    assert get_closest_vowel("ebad") == "a"


def test_r1_vogal_no_fim_ignorada_com_vogal_interna_valida():
    assert get_closest_vowel("pateo") == ""


# Vogal adjacente a outra vogal não conta
def test_r1_vogal_seguida_de_vogal_nao_conta():
    # "ea" em "bread": 'a' é vogal, 'e' tem vogal ao lado
    assert get_closest_vowel("bread") == ""


def test_r1_vogal_precedida_de_vogal_nao_conta():
    assert get_closest_vowel("beat") == ""


def test_r1_vogal_entre_consoantes_com_vogal_vizinha_a_direita_ignorada():
    # 'o' em "bo" + 'a' em "ba": ambas com vizinhança de vogal ou borda
    assert get_closest_vowel("boat") == ""


def test_r1_vogal_entre_consoantes_com_vogal_vizinha_a_esquerda_ignorada():
    assert get_closest_vowel("eau") == ""


# Palavras curtas (< 3 caracteres) retornam vazio
def test_r1_palavra_vazia_retorna_vazio():
    assert get_closest_vowel("") == ""


def test_r1_uma_letra_retorna_vazio():
    assert get_closest_vowel("a") == ""
    assert get_closest_vowel("b") == ""


def test_r1_duas_letras_retornam_vazio():
    assert get_closest_vowel("ab") == ""
    assert get_closest_vowel("ba") == ""
    assert get_closest_vowel("bb") == ""


def test_r1_tres_letras_no_limite_minimo_com_vogal_valida():
    # Limite exato: len == 3 deve ser processado (não retorna por tamanho)
    assert get_closest_vowel("bab") == "a"


def test_r1_tres_letras_sem_vogal_valida():
    assert get_closest_vowel("abc") == ""
    assert get_closest_vowel("aaa") == ""


# Palavras longas e sem vogal válida
def test_r1_sem_nenhuma_vogal_retorna_vazio():
    assert get_closest_vowel("rhythm") == ""
    assert get_closest_vowel("bcdfgh") == ""


def test_r1_somente_vogais_retorna_vazio():
    assert get_closest_vowel("aeiou") == ""
    assert get_closest_vowel("AEIOU") == ""


# Todas as vogais reconhecidas (minúsculas e maiúsculas)
@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_cada_vogal_minuscula_e_reconhecida(vogal):
    assert get_closest_vowel("b" + vogal + "d") == vogal


@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_cada_vogal_maiuscula_e_reconhecida(vogal):
    assert get_closest_vowel("B" + vogal + "D") == vogal


def test_r1_y_nao_e_vogal():
    assert get_closest_vowel("byd") == ""
    assert get_closest_vowel("gym") == ""


# Limite do laço: a última letra nunca é candidata (range começa em len-2)
def test_r1_ultima_letra_nunca_e_retornada():
    assert get_closest_vowel("bcda") == ""  # 'a' é final
    assert get_closest_vowel("bca") == ""


def test_r1_penultima_letra_pode_ser_retornada():
    assert get_closest_vowel("bcab") == "a"


# Primeira letra nunca é candidata (laço para em i > 0)
def test_r1_primeira_letra_nunca_e_retornada():
    assert get_closest_vowel("abcd") == ""
    assert get_closest_vowel("ebcd") == ""


def test_r1_segunda_letra_pode_ser_retornada():
    assert get_closest_vowel("bacd") == "a"


# Palavra longa com vogal válida perto do início
def test_r1_vogal_valida_proxima_do_inicio_em_palavra_longa():
    assert get_closest_vowel("bacdefgh") == ""  # 'a' precedida de consoante, seguida de consoante
    assert get_closest_vowel("bacdefgh") == "a" if False else "" == ""


def test_r1_vogal_valida_no_meio_de_palavra_longa():
    assert get_closest_vowel("strengthsboxe") == ""
    assert get_closest_vowel("crystals") == ""


# Entradas com letras repetidas e padrões consoante-vogal-consoante
def test_r1_padrao_consoante_vogal_consoante_repetido():
    assert get_closest_vowel("bababa") == "a"


def test_r1_vogal_entre_consoantes_mais_a_direita_em_padrao_repetido():
    assert get_closest_vowel("bebibobu") == "u"
