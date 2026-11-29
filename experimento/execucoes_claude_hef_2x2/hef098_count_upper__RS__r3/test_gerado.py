import pytest
from alvo import count_upper


# R1 — Conta vogais maiúsculas (AEIOU) apenas em índices pares (0, 2, 4, ...)


# Exemplos da docstring
def test_r1_docstring_exemplo_aBCdEf_retorna_1():
    assert count_upper('aBCdEf') == 1


def test_r1_docstring_exemplo_abcdefg_retorna_0():
    assert count_upper('abcdefg') == 0


def test_r1_docstring_exemplo_dBBE_retorna_0():
    assert count_upper('dBBE') == 0


# Caminho do laço: string vazia (laço não executa)
def test_r1_string_vazia_retorna_0():
    assert count_upper('') == 0


# Um único caractere (índice 0, par)
def test_r1_um_caractere_vogal_maiuscula_retorna_1():
    assert count_upper('A') == 1


def test_r1_um_caractere_consoante_maiuscula_retorna_0():
    assert count_upper('B') == 0


def test_r1_um_caractere_vogal_minuscula_retorna_0():
    assert count_upper('a') == 0


# Índices pares contam, índices ímpares não contam
def test_r1_vogal_maiuscula_em_indice_par_zero_conta():
    assert count_upper('AbcdE') == 2  # índices 0 e 4


def test_r1_vogal_maiuscula_em_indice_impar_nao_conta():
    assert count_upper('bAcd') == 0  # 'A' no índice 1 (ímpar)


def test_r1_vogal_maiuscula_no_primeiro_indice_impar_nao_conta():
    assert count_upper('xE') == 0  # 'E' no índice 1


def test_r1_vogal_maiuscula_no_segundo_indice_par_conta():
    assert count_upper('xyO') == 1  # 'O' no índice 2


# Limites de índice: primeiro e último índice par/ímpar
def test_r1_ultimo_indice_par_com_tamanho_impar_conta():
    assert count_upper('bcdeU') == 1  # 'U' no índice 4 (último, par)


def test_r1_ultimo_indice_impar_com_tamanho_par_nao_conta():
    assert count_upper('bcdU') == 0  # 'U' no índice 3 (último, ímpar)


def test_r1_string_com_um_par_so_indice_zero_vogal_conta():
    assert count_upper('AB') == 1  # índices 0 (A, par) e 1 (B, ímpar)


def test_r1_string_com_um_par_so_indice_um_vogal_nao_conta():
    assert count_upper('BA') == 0  # 'A' no índice 1 (ímpar)


# Todas as vogais maiúsculas em posições pares
def test_r1_todas_vogais_maiusculas_em_indices_pares():
    assert count_upper('AxExIxOxU') == 5  # índices 0,2,4,6,8


# Todas as vogais maiúsculas em posições ímpares
def test_r1_todas_vogais_maiusculas_em_indices_impares_retorna_0():
    assert count_upper('xAxExIxOxU') == 0  # índices 1,3,5,7,9


# Apenas as cinco vogais maiúsculas (cada uma individualmente em índice par)
@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_cada_vogal_maiuscula_em_indice_par_conta(vogal):
    assert count_upper(vogal) == 1


# Vogais minúsculas não contam
def test_r1_vogais_minusculas_em_indices_pares_retornam_0():
    assert count_upper('aeiouaeiou') == 0


# Consoantes maiúsculas não contam
def test_r1_consoantes_maiusculas_retornam_0():
    assert count_upper('BCDFGHJKLMNPQRSTVWXYZ') == 0


# Mistura de maiúsculas e minúsculas
def test_r1_mistura_vogais_maiusculas_e_minusculas_em_pares():
    assert count_upper('AaEeIiOoUu') == 3  # índices pares: A(0), E(2), I(4), O(6), U(8)? ver abaixo


def test_r1_mistura_maiuscula_minuscula_contagem_correta():
    # índices: 0='A'(par,conta) 1='a' 2='E'(par,conta) 3='e' 4='I'(par,conta)
    assert count_upper('AaEeI') == 3


# Caracteres não alfabéticos e espaços em posições pares não afetam a contagem
def test_r1_digitos_e_simbolos_nao_contam():
    assert count_upper('1A2E3I') == 0  # vogais em índices ímpares (1,3,5)


def test_r1_espacos_em_indices_pares_nao_contam_mas_nao_quebram():
    assert count_upper(' A A') == 1  # índices 0(' '),2('A') ; índice 1(' ') ... ver regra


def test_r1_caracteres_acentuados_maiusculos_nao_contam():
    assert count_upper('ÁÉÍÓÚ') == 0


# Múltiplas ocorrências na mesma string, alternando posições
def test_r1_vogais_maiusculas_alternando_paridade():
    assert count_upper('EAEAEA') == 3  # índices pares: E(0), E(2), E(4)


# String longa
def test_r1_string_longa_contagem_em_indices_pares():
    s = 'A' * 100  # 100 caracteres, todos índices pares são 'A'
    assert count_upper(s) == 50


def test_r1_string_longa_somente_impares_com_vogais_retorna_0():
    s = 'bAbEbIbObU' * 10  # vogais maiúsculas apenas em índices ímpares
    assert count_upper(s) == 0


# Retorno é inteiro
def test_r1_retorno_e_inteiro():
    assert isinstance(count_upper('AEIOU'), int)


# Entrada inválida: o código não valida tipo; não-string gera erro de tipo
def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        count_upper(None)


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        count_upper(12345)
