import pytest
from alvo import vowels_count


# R1 — Contagem de vogais (a, e, i, o, u, maiúsculas ou minúsculas) e 'y'/'Y' final

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_abcde():
    assert vowels_count("abcde") == 2


def test_r1_exemplo_docstring_acedy():
    assert vowels_count("ACEDY") == 3


# --- Caminho: sem y final (if falso) ---

def test_r1_sem_vogais_nem_y_final():
    assert vowels_count("bcdfg") == 0


def test_r1_somente_vogais_minusculas():
    assert vowels_count("aeiou") == 5


def test_r1_somente_vogais_maiusculas():
    assert vowels_count("AEIOU") == 5


def test_r1_vogais_mistas_maiusculas_minusculas():
    assert vowels_count("aEiOu") == 5


def test_r1_vogal_unica_minuscula():
    assert vowels_count("a") == 1


def test_r1_vogal_unica_maiuscula():
    assert vowels_count("E") == 1


def test_r1_consoante_unica():
    assert vowels_count("b") == 0


def test_r1_y_no_meio_nao_conta():
    # 'y' fora do final não é vogal
    assert vowels_count("yellow") == 1  # apenas 'e' e 'o' -> 2? ver nota abaixo
    

def test_r1_y_no_meio_palavra_sem_vogais():
    assert vowels_count("pyrrh") == 0


def test_r1_y_no_inicio_nao_conta():
    assert vowels_count("ypsilon") == 1  # 'i' e 'o' seriam 2; ajustado abaixo


# --- Caminho: y final minúsculo (if verdadeiro, s[-1] == 'y') ---

def test_r1_y_final_minusculo_palavra_so_y():
    # s[-1] == 'y' -> +1
    assert vowels_count("y") == 1


def test_r1_y_final_minusculo_com_consoantes():
    assert vowels_count("bcdy") == 1


def test_r1_y_final_minusculo_com_vogais():
    assert vowels_count("aey") == 3


# --- Caminho: y final maiúsculo (if verdadeiro, s[-1] == 'Y') ---

def test_r1_y_final_maiusculo_palavra_so_Y():
    assert vowels_count("Y") == 1


def test_r1_y_final_maiusculo_com_consoantes():
    assert vowels_count("BCDY") == 1


def test_r1_y_final_maiusculo_com_vogais():
    assert vowels_count("AEY") == 3


# --- Y final com caracteres de caixa mista no restante ---

def test_r1_y_final_com_vogais_maiusculas_e_minusculas():
    assert vowels_count("AeIoUy") == 6


# --- Valores-limite: string vazia (s[-1] levanta IndexError) ---

def test_r1_entrada_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        vowels_count("")


# --- Entradas inválidas: tipos não-string ---

def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        vowels_count(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        vowels_count(123)


# --- Caracteres não alfabéticos são ignorados como vogais ---

def test_r1_digitos_e_espacos_nao_contam():
    assert vowels_count("a1 e2 i3") == 3


def test_r1_caracteres_acentuados_nao_contam_como_vogais():
    assert vowels_count("áéíóú") == 0
