import pytest
from alvo import vowels_count


# ---------------------------------------------------------------------------
# R1 — Contagem de vogais 'aeiouAEIOU' + 'y'/'Y' somente no final da palavra
# ---------------------------------------------------------------------------

# Exemplos oficiais da docstring
def test_r1_exemplo_docstring_abcde():
    assert vowels_count("abcde") == 2


def test_r1_exemplo_docstring_acedy():
    assert vowels_count("ACEDY") == 3


# Caminho: sem 'y' final (if falso) -- apenas contagem de vogais
def test_r1_somente_vogais_minusculas():
    assert vowels_count("aeiou") == 5


def test_r1_somente_vogais_maiusculas():
    assert vowels_count("AEIOU") == 5


def test_r1_vogais_mistas_maiusculas_minusculas():
    assert vowels_count("aEiOu") == 5


def test_r1_sem_vogais_nem_y():
    assert vowels_count("bcdfg") == 0


def test_r1_consoantes_com_y_no_meio_nao_contam():
    # 'y' no meio nao e vogal; so conta quando esta no final
    assert vowels_count("pyramid") == 2  # 'a', 'i'; 'y' no meio nao conta




# Caminho: if verdadeiro com 'y' minusculo no final
def test_r1_y_minusculo_no_final_conta():
    assert vowels_count("happy") == 2  # 'a' + 'y' final


def test_r1_y_minusculo_no_final_sem_outras_vogais():
    assert vowels_count("sky") == 1  # apenas 'y' final


# Caminho: if verdadeiro com 'Y' maiusculo no final
def test_r1_y_maiusculo_no_final_conta():
    assert vowels_count("HAPPY") == 2  # 'A' + 'Y' final


def test_r1_y_maiusculo_no_final_sem_outras_vogais():
    assert vowels_count("SKY") == 1


def test_r1_y_no_final_com_vogais_antes():
    assert vowels_count("aeiouy") == 6  # 5 vogais + 'y' final


def test_r1_Y_final_misturado_minusculas():
    assert vowels_count("aeiouY") == 6


# Valores-limite de tamanho da string
def test_r1_string_de_um_caractere_vogal():
    assert vowels_count("a") == 1


def test_r1_string_de_um_caractere_consoante():
    assert vowels_count("b") == 0


def test_r1_string_de_um_caractere_y_minusculo():
    # 'y' e o ultimo caractere -> conta via if
    assert vowels_count("y") == 1


def test_r1_string_de_um_caractere_y_maiusculo():
    assert vowels_count("Y") == 1


def test_r1_string_de_dois_caracteres_y_final():
    assert vowels_count("by") == 1


def test_r1_string_de_dois_caracteres_vogal_final_nao_dobra():
    # 'a' no final nao acionam o if de 'y'; conta apenas uma vez
    assert vowels_count("ba") == 1


# Caracteres nao alfabeticos / espacos / digitos
def test_r1_string_com_espacos_e_pontuacao():
    assert vowels_count("a e i!") == 3


def test_r1_string_com_digitos():
    assert vowels_count("a1e2i3o4u5") == 5


def test_r1_string_terminando_com_caractere_nao_letra_nao_conta_y():
    # o ultimo caractere nao e 'y' -> if falso
    assert vowels_count("py!") == 0


def test_r1_string_com_espaco_no_final_nao_conta_y():
    assert vowels_count("sky ") == 0


# Entradas invalidas: a implementacao atual nao trata None/vazio
def test_r1_string_vazia_levanta_indexerror():
    # s[-1] em string vazia gera IndexError; o comportamento atual e este
    with pytest.raises(IndexError):
        vowels_count("")


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        vowels_count(None)


def test_r1_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        vowels_count(123)


def test_r1_lista_de_caracteres_levanta_erro_ou_contagem():
    # s[-1] funciona em lista; 'c in vowels' sobre str tambem funciona.
    # Fixa o comportamento atual: lista de strings de 1 char.
    assert vowels_count(["a", "e", "y"]) == 3  # 'a','e' em vowels; 'y' no fim -> +1


def test_r1_palavra_longa_com_y_final():
    assert vowels_count("supercalifragilisticexpialidociousy") == 17
