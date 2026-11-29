import pytest
from alvo import count_upper


# R1 - Conta apenas vogais maiúsculas (AEIOU) em índices pares (0, 2, 4, ...)

def test_r1_docstring_exemplo_aBCdEf_retorna_1():
    assert count_upper('aBCdEf') == 1


def test_r1_docstring_exemplo_abcdefg_retorna_0():
    assert count_upper('abcdefg') == 0


def test_r1_docstring_exemplo_dBBE_retorna_0():
    assert count_upper('dBBE') == 0


def test_r1_string_vazia_retorna_0():
    assert count_upper('') == 0


def test_r1_um_caractere_vogal_maiuscula_no_indice_0_conta():
    assert count_upper('A') == 1


def test_r1_um_caractere_vogal_maiuscula_no_indice_0_nao_conta_se_nao_for_vogal():
    assert count_upper('B') == 0


def test_r1_um_caractere_minuscula_no_indice_0_nao_conta():
    assert count_upper('a') == 0


def test_r1_vogal_maiuscula_no_indice_impar_nao_conta():
    # 'bE' -> E está no índice 1 (ímpar)
    assert count_upper('bE') == 0


def test_r1_vogal_maiuscula_no_indice_par_2_conta():
    # 'bbE' -> E está no índice 2 (par)
    assert count_upper('bbE') == 1


def test_r1_todas_vogais_maiusculas_em_indices_pares_conta_todas():
    # 'AEIOU' -> índices 0,1,2,3,4; pares: 0,2,4 -> A, I, U
    assert count_upper('AEIOU') == 3


def test_r1_todas_vogais_maiusculas_em_posicoes_pares_de_string_longa():
    # índices pares 0,2,4,6,8 com vogais maiúsculas
    assert count_upper('AxExIxOxU') == 5


def test_r1_consoantes_maiusculas_em_indices_pares_nao_contam():
    assert count_upper('BCDFGH') == 0


def test_r1_vogais_minusculas_em_indices_pares_nao_contam():
    assert count_upper('aeiou') == 0


def test_r1_mistura_vogais_maiusculas_e_minusculas_conta_apenas_maiusculas():
    # índices pares: 0='A'(conta), 2='i'(não), 4='O'(conta)
    assert count_upper('AbiCO') == 2


def test_r1_vogal_maiuscula_no_ultimo_indice_par_conta():
    # comprimento 5 -> último índice par é 4
    assert count_upper('bcdeA') == 1


def test_r1_vogal_maiuscula_no_ultimo_indice_impar_nao_conta():
    # comprimento 4 -> último índice é 3 (ímpar)
    assert count_upper('bcdA') == 0


def test_r1_vogal_maiuscula_apenas_no_indice_impar_ao_fim_nao_conta():
    assert count_upper('xxxxxxxE') == 0




def test_r1_caracteres_especiais_nao_contam():
    assert count_upper('@#$%^&') == 0


def test_r1_vogais_acentuadas_maiusculas_nao_contam():
    # 'Á' não está em "AEIOU"
    assert count_upper('Á') == 0




def test_r1_string_somente_com_vogal_maiuscula_em_todos_pares_conta_metade_arredondada_para_cima():
    # 'AAAA' -> índices pares 0,2 -> 2
    assert count_upper('AAAA') == 2


def test_r1_string_de_comprimento_par_com_vogais_em_pares_e_impares():
    # 'AAAA' com índices pares 0 e 2 contam; ímpares 1 e 3 não
    assert count_upper('AAAA') == 2
    assert count_upper('xAxA') == 0


def test_r1_retorno_e_inteiro():
    resultado = count_upper('AEIOU')
    assert isinstance(resultado, int)
    assert resultado == 3


def test_r1_entrada_nao_string_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        count_upper(12345)


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        count_upper(None)


def test_r1_entrada_lista_de_caracteres_funciona_como_sequencia():
    # len e indexação funcionam em listas; 'in' com string verifica membership
    assert count_upper(['A', 'b', 'E']) == 2
