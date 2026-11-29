import pytest

from alvo import vowels_count


# R1 — Contagem de vogais (a, e, i, o, u), com 'y' contando apenas
# quando estiver no final da palavra. Maiúsculas também contam.

# --- Exemplos da docstring ---

def test_r1_exemplo_abcde_retorna_2():
    assert vowels_count("abcde") == 2


def test_r1_exemplo_acedy_maiusculas_com_y_final_retorna_3():
    assert vowels_count("ACEDY") == 3


# --- Vogais básicas ---

def test_r1_apenas_vogais_minusculas():
    assert vowels_count("aeiou") == 5


def test_r1_apenas_vogais_maiusculas():
    assert vowels_count("AEIOU") == 5


def test_r1_vogais_mistas_maiusculas_e_minusculas():
    assert vowels_count("AeIoU") == 5


def test_r1_palavra_sem_vogais_retorna_0():
    assert vowels_count("bcdfg") == 0


# --- Fronteiras: string vazia e caracteres isolados ---

def test_r1_string_vazia_retorna_0():
    assert vowels_count("") == 0


def test_r1_uma_vogal_retorna_1():
    assert vowels_count("a") == 1


def test_r1_uma_consoante_retorna_0():
    assert vowels_count("b") == 0


# --- 'y' como vogal apenas no final da palavra ---

def test_r1_y_no_final_conta_como_vogal():
    assert vowels_count("y") == 1


def test_r1_y_no_final_de_palavra_com_consoantes():
    assert vowels_count("pny") == 1


def test_r1_y_no_meio_nao_conta():
    assert vowels_count("pyt") == 0


def test_r1_y_no_inicio_nao_conta():
    assert vowels_count("yes") == 1  # apenas o 'e' conta; 'y' inicial não


def test_r1_y_maiusculo_no_final_conta():
    assert vowels_count("PY") == 1


def test_r1_y_no_final_com_vogais_anteriores():
    assert vowels_count("ayy") == 2  # 'a' + 'y' final; 'y' do meio não conta


def test_r1_varios_y_no_meio_nao_contam():
    assert vowels_count("sydney") == 1  # apenas 'e'; 'y' final não é o caso aqui


def test_r1_y_final_apos_vogal_conta_uma_vez():
    assert vowels_count("ay") == 2


# --- Palavras comuns ---

@pytest.mark.parametrize(
    "palavra, esperado",
    [
        ("hello", 2),
        ("world", 1),
        ("python", 1),
        ("programming", 3),
    ],
)
def test_r1_palavras_comuns(palavra, esperado):
    assert vowels_count(palavra) == esperado
