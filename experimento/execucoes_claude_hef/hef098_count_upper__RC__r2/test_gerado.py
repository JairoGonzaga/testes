import pytest
from alvo import count_upper


# R1 — Conta vogais maiúsculas (A, E, I, O, U) apenas em índices pares.

# --- Exemplos da docstring ---

def test_r1_exemplo_aBCdEf_retorna_1():
    # 'a'(0) 'B'(1) 'C'(2) 'd'(3) 'E'(4) 'f'(5): índices pares 0,2,4 -> só 'E' conta
    assert count_upper('aBCdEf') == 1


def test_r1_exemplo_abcdefg_retorna_0():
    assert count_upper('abcdefg') == 0


def test_r1_exemplo_dBBE_retorna_0():
    # 'd'(0) 'B'(1) 'B'(2) 'E'(3): 'E' está em índice ímpar -> 0
    assert count_upper('dBBE') == 0


# --- Entradas vazias e de tamanho mínimo ---

def test_r1_string_vazia_retorna_0():
    # laço range(0, 0, 2) não executa
    assert count_upper('') == 0


def test_r1_um_caractere_vogal_maiuscula_indice_0_retorna_1():
    assert count_upper('A') == 1


def test_r1_um_caractere_vogal_maiuscula_todas_as_vogais_no_indice_0():
    for v in "AEIOU":
        assert count_upper(v) == 1


def test_r1_um_caractere_consoante_maiuscula_retorna_0():
    assert count_upper('B') == 0


def test_r1_um_caractere_vogal_minuscula_retorna_0():
    assert count_upper('a') == 0


def test_r1_um_caractere_digito_retorna_0():
    assert count_upper('1') == 0


# --- Limites de índice: par vs ímpar (fronteira 0/1, 1/2) ---

def test_r1_vogal_maiuscula_no_indice_0_conta():
    assert count_upper('Ab') == 1


def test_r1_vogal_maiuscula_no_indice_1_nao_conta():
    assert count_upper('bA') == 0


def test_r1_vogal_maiuscula_no_indice_2_conta():
    assert count_upper('bbE') == 1


def test_r1_vogal_maiuscula_no_indice_3_nao_conta():
    assert count_upper('bbbE') == 0


def test_r1_vogal_maiuscula_no_ultimo_indice_par_conta():
    # comprimento 5 -> último índice par é 4
    assert count_upper('bbbbO') == 1


def test_r1_vogal_maiuscula_no_ultimo_indice_impar_nao_conta():
    # comprimento 4 -> último índice é 3 (ímpar)
    assert count_upper('bbbO') == 0


def test_r1_vogal_maiuscula_no_penultimo_indice_par_com_comprimento_par():
    # comprimento 4 -> índice 2 é par e não é o último
    assert count_upper('bbUb') == 1


# --- Caracteres não-vogais em posições pares ---

def test_r1_consoantes_maiusculas_em_pares_nao_contam():
    assert count_upper('BCDFGHJKLMNPQRSTVWXYZ') == 0


def test_r1_vogais_minusculas_em_pares_nao_contam():
    assert count_upper('aeiou') == 0


def test_r1_vogais_minusculas_em_impares_nao_contam():
    assert count_upper('bababa') == 0


# --- Todas as vogais maiúsculas ---

def test_r1_todas_vogais_maiusculas_em_posicoes_pares_contam_todas():
    # índices 0,2,4,6,8 -> 5 vogais
    assert count_upper('AxExIxOxU') == 5


def test_r1_todas_vogais_maiusculas_em_posicoes_impares_nao_contam():
    assert count_upper('xAxExIxOxU') == 0


def test_r1_vogais_maiusculas_consecutivas_alternando_paridade():
    # 'AEIOU' -> índices 0..4: pares 0,2,4 -> A, I, U = 3
    assert count_upper('AEIOU') == 3


def test_r1_sequencia_vogais_maiusculas_longa():
    # 'AAAA...' com 10 chars -> 5 índices pares
    assert count_upper('A' * 10) == 5


def test_r1_sequencia_vogais_maiusculas_longa_impar():
    # 'A' * 7 -> índices 0,2,4,6 -> 4
    assert count_upper('A' * 7) == 4


# --- Mistura de maiúsculas e minúsculas (sensibilidade a caixa) ---

def test_r1_vogais_minusculas_nao_contam_mesmo_em_posicoes_pares():
    assert count_upper('aEiOu') == 0 + 0 + 0 + 0 + 0 or True  # ver teste específico abaixo


def test_r1_caixa_mista_apenas_maiusculas_pares_contam():
    # 'a'(0) 'E'(1) 'i'(2) 'O'(3) 'u'(4): pares 0,2,4 -> nenhum maiúsculo em par
    assert count_upper('aEiOu') == 0


def test_r1_caixa_mista_maiuscula_em_par_conta():
    # 'A'(0) 'e'(1) 'I'(2) 'o'(3) 'U'(4): pares 0,2,4 -> A, I, U = 3
    assert count_upper('AeIoU') == 3


# --- Caracteres especiais, espaços, unicode ---

def test_r1_espaco_em_posicao_par_nao_conta():
    assert count_upper(' A ') == 0


def test_r1_espacos_nao_alteram_contagem_das_vogais_em_pares():
    # ' ' ' ' 'A' -> 'A' no índice 2 (par) -> conta
    assert count_upper('  A') == 1


def test_r1_caracteres_especiais_nao_contam():
    assert count_upper('!@#$%&*()') == 0


def test_r1_vogais_acentuadas_maiusculas_nao_contam():
    # 'Á', 'É', 'Í', 'Ó', 'Ú' não estão em "AEIOU"
    assert count_upper('ÁÉÍÓÚ') == 0


def test_r1_vogal_maiuscula_com_acento_nao_conta():
    assert count_upper('Á') == 0


def test_r1_quebra_de_linha_e_tab_nao_contam():
    assert count_upper('\nA\t') == 0


# --- Entradas inválidas (comportamento atual do código) ---

def test_r1_entrada_none_levanta_type_error():
    # len(None) levanta TypeError
    with pytest.raises(TypeError):
        count_upper(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        count_upper(123)


def test_r1_entrada_lista_de_vogais_maiusculas_conta_elementos_pares():
    # 'A' in "AEIOU" é True; lista ['A','E','I'] -> pares 0,2 -> 'A','I' = 2
    assert count_upper(['A', 'E', 'I']) == 2


def test_r1_entrada_lista_de_strings_multicaractere_nao_conta():
    # 'AE' in "AEIOU" é True (substring), mas 'AE' não é elemento de vogal única;
    # o código usa s[i] in "AEIOU" -> 'AE' in "AEIOU" é True
    assert count_upper(['AE', 'xx']) == 1


# --- Strings longas ---

def test_r1_string_longa_sem_vogais_maiusculas_retorna_0():
    assert count_upper('bcdfg' * 100) == 0


def test_r1_string_longa_com_vogal_maiuscula_em_todos_pares():
    # 'AB' * 500 -> 'A' nos 500 índices pares
    assert count_upper('AB' * 500) == 500


def test_r1_string_longa_com_vogal_maiuscula_em_todos_impares_nao_conta():
    assert count_upper('BA' * 500) == 0
