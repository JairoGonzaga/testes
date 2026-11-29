import pytest
from alvo import count_upper


# R1: conta vogais maiúsculas (A, E, I, O, U) apenas em índices pares (0, 2, 4, ...)

# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_docstring_aBCdEf_retorna_1():
    # 'a' (idx 0) minúscula, 'C' (idx 2) consoante, 'E' (idx 4) vogal maiúscula em índice par
    assert count_upper('aBCdEf') == 1


def test_r1_exemplo_docstring_abcdefg_retorna_0():
    assert count_upper('abcdefg') == 0


def test_r1_exemplo_docstring_dBBE_retorna_0():
    # 'E' está no índice 3 (ímpar), por isso não conta
    assert count_upper('dBBE') == 0


# --- Caminho do laço: string vazia e tamanhos pequenos ---

def test_r1_string_vazia_retorna_0():
    # range(0, 0, 2) não itera
    assert count_upper('') == 0


def test_r1_um_caractere_vogal_maiuscula_no_indice_0_conta():
    assert count_upper('A') == 1


def test_r1_um_caractere_vogal_minuscula_no_indice_0_nao_conta():
    assert count_upper('a') == 0


def test_r1_um_caractere_consoante_maiuscula_nao_conta():
    assert count_upper('B') == 0


def test_r1_dois_caracteres_vogal_maiuscula_so_no_indice_1_nao_conta():
    # índice 1 é ímpar
    assert count_upper('aE') == 0


def test_r1_dois_caracteres_vogal_maiuscula_no_indice_0_conta():
    assert count_upper('Ea') == 1


def test_r1_dois_caracteres_ambas_vogais_maiusculas_conta_apenas_par():
    # 'U' no índice 0 conta, 'O' no índice 1 não
    assert count_upper('UO') == 1


# --- Limites de índice: pares vs ímpares ---

def test_r1_vogal_no_indice_par_1_nao_conta():
    # índice 1 é ímpar
    assert count_upper('xE') == 0


def test_r1_vogal_no_indice_par_2_conta():
    assert count_upper('xyE') == 1


def test_r1_vogal_no_indice_impar_3_nao_conta():
    assert count_upper('xyzE') == 0


def test_r1_vogal_no_indice_par_4_conta():
    assert count_upper('abcdE') == 1


def test_r1_vogal_no_indice_impar_5_nao_conta():
    assert count_upper('abcdeF') == 0 and count_upper('abcdeE') == 0


# --- Caminho do if: cada vogal maiúscula e não-vogais ---

@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_cada_vogal_maiuscula_em_indice_par_conta(vogal):
    assert count_upper(vogal) == 1


@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_cada_vogal_minuscula_em_indice_par_nao_conta(vogal):
    assert count_upper(vogal) == 0


@pytest.mark.parametrize("consoante", ["B", "C", "D", "Z", "Y", "W"])
def test_r1_consoante_maiuscula_em_indice_par_nao_conta(consoante):
    assert count_upper(consoante) == 0


@pytest.mark.parametrize("caractere", ["1", "9", " ", "!", "@", "_", "\n"])
def test_r1_nao_letra_em_indice_par_nao_conta(caractere):
    assert count_upper(caractere) == 0


def test_r1_caracteres_acentuados_maiusculos_nao_contam():
    # 'É' e 'Ô' não estão em "AEIOU"
    assert count_upper('É') == 0
    assert count_upper('Ô') == 0


def test_r1_comparacao_é_por_pertencimento_a_substring_de_AEIOU():
    # Comportamento atual: 'in' sobre string vazia é True, mas o laço nunca
    # passa caractere vazio, pois s[i] tem sempre tamanho 1.
    assert count_upper('') == 0


# --- Ocorrências múltiplas e mistura ---

def test_r1_todas_vogais_maiusculas_em_indices_pares():
    # índices 0,2,4,6,8 -> 'A','E','I','O','U'
    assert count_upper('AxExIxOxU') == 5


def test_r1_todas_vogais_maiusculas_em_indices_impares_nao_contam():
    # 'A' em 1, 'E' em 3, 'I' em 5, 'O' em 7, 'U' em 9
    assert count_upper('xAxExIxOxU') == 0


def test_r1_mistura_maiusculas_e_minusculas_em_pares():
    # índices pares: 0 'A' (conta), 2 'e' (não), 4 'I' (conta), 6 'o' (não)
    assert count_upper('AbeCIdoF') == 2


def test_r1_string_longa_sem_vogais_maiusculas_retorna_0():
    assert count_upper('bcdfghjklmnpqrstvwxyz' * 3) == 0


def test_r1_string_longa_com_vogais_maiusculas_em_pares():
    s = "AbCdEfGhIjKlOmNpUq"  # pares: A(0), E(4), I(8), O(12), U(16)
    assert count_upper(s) == 5


def test_r1_contagem_nao_depende_de_consoantes_nos_impares():
    assert count_upper('AzEzIzOzU') == 5


# --- Entradas inválidas ---

def test_r1_entrada_none_levanta_TypeError():
    with pytest.raises(TypeError):
        count_upper(None)


def test_r1_entrada_inteiro_levanta_TypeError():
    with pytest.raises(TypeError):
        count_upper(123)


def test_r1_entrada_lista_de_caracteres_funciona_com_indexacao():
    # Comportamento atual: lista também é indexável e 'in' funciona com elementos
    assert count_upper(['A', 'b', 'E']) == 2
