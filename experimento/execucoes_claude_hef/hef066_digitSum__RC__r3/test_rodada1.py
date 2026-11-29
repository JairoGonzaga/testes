"""Testes de regressão para digitSum.

Fixam o comportamento atual (em produção) da função: soma dos códigos ASCII
apenas dos caracteres maiúsculos da string de entrada.
"""
import pytest

from alvo import digitSum


# R1 — Soma dos códigos ASCII dos caracteres maiúsculos

def test_r1_exemplo_string_vazia_retorna_zero():
    assert digitSum("") == 0


def test_r1_exemplo_abAB_soma_apenas_maiusculas():
    # 'A' = 65, 'B' = 66
    assert digitSum("abAB") == 131


def test_r1_exemplo_abcCd_soma_apenas_maiusculas():
    # 'C' = 67
    assert digitSum("abcCd") == 67


def test_r1_exemplo_helloE_soma_apenas_maiusculas():
    # 'E' = 69
    assert digitSum("helloE") == 69


def test_r1_exemplo_woArBld_soma_apenas_maiusculas():
    # 'A' = 65, 'B' = 66
    assert digitSum("woArBld") == 131


def test_r1_exemplo_aAaaaXa_soma_apenas_maiusculas():
    # 'A' = 65, 'X' = 88
    assert digitSum("aAaaaXa") == 153


# R1 — Caminho do if (s == "") e caminho do laço/generator

def test_r1_ramo_if_entrada_vazia_nao_percorre_laco():
    # Caminho com return imediato (if s == "": return 0)
    assert digitSum("") == 0


def test_r1_ramo_laco_string_sem_maiusculas_retorna_zero():
    # Laço percorre todos os caracteres, todos caem no else (0)
    assert digitSum("abcdef") == 0


def test_r1_ramo_laco_apenas_maiusculas():
    # Todos os caracteres caem no ramo ord(char)
    assert digitSum("ABC") == 65 + 66 + 67


def test_r1_ramo_laco_misto_maiusculas_e_minusculas():
    assert digitSum("aBcD") == 66 + 68


# R1 — Valores-limite de isupper() (fronteiras ASCII ao redor de 'A'..'Z')

def test_r1_limite_inferior_antes_de_A_nao_conta():
    # '@' = 64, imediatamente antes de 'A'
    assert digitSum("@") == 0


def test_r1_limite_inferior_A_conta():
    # 'A' = 65, primeiro maiúsculo
    assert digitSum("A") == 65


def test_r1_limite_superior_Z_conta():
    # 'Z' = 90, último maiúsculo
    assert digitSum("Z") == 90


def test_r1_limite_superior_depois_de_Z_nao_conta():
    # '[' = 91, imediatamente após 'Z'
    assert digitSum("[") == 0


def test_r1_limite_minusculas_a_e_z_nao_contam():
    assert digitSum("az") == 0


def test_r1_limite_minusculas_extremos_com_maiusculas():
    # 'a' (97) e 'z' (122) não entram; 'A' (65) e 'Z' (90) entram
    assert digitSum("aAzZ") == 65 + 90


# R1 — Caracteres não alfabéticos (dígitos, espaços, pontuação)

def test_r1_digitos_nao_contam():
    assert digitSum("0123456789") == 0


def test_r1_espacos_e_pontuacao_nao_contam():
    assert digitSum(" !?.,") == 0


def test_r1_misto_com_digitos_e_maiusculas():
    assert digitSum("A1B2C3") == 65 + 66 + 67


# R1 — Entradas inválidas / tipos não string

def test_r1_entrada_none_levanta_erro():
    # s == "" é False para None; a iteração sobre None falha
    with pytest.raises(TypeError):
        digitSum(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        digitSum(123)


def test_r1_entrada_lista_de_caracteres_funciona_como_iteravel():
    # Lista de strings de um caractere: isupper() é aplicado a cada item
    assert digitSum(["A", "b", "C"]) == 65 + 67


def test_r1_entrada_lista_vazia_retorna_zero():
    # [] != "" então passa pelo laço, soma vazia = 0
    assert digitSum([]) == 0


# R1 — Caracteres Unicode maiúsculos (comportamento atual de isupper/ord)

def test_r1_unicode_maiuscula_acentuada_conta_pelo_codigo_unicode():
    # 'É' = 201
    assert digitSum("É") == 201


def test_r1_unicode_minuscula_acentuada_nao_conta():
    # 'é' não é maiúscula
    assert digitSum("é") == 0


def test_r1_string_com_um_unico_maiusculo_repetido():
    assert digitSum("AAAA") == 65 * 4


def test_r1_string_longa_com_maiusculas_esparsas():
    s = "a" * 1000 + "Z" + "b" * 1000 + "Y"
    assert digitSum(s) == 90 + 89


# ---- testes adicionais (rodada 1) ----
from alvo import digitSum


def test_r1_entrada_XXXX_retorna_soma_dos_maiusculos_nao_zero():
    # Original: "XXXX" não é vazia, então soma 'X' (88) quatro vezes = 352.
    # Versão mutada (if s == "XXXX": return 0) retornaria 0.
    assert digitSum("XXXX") == 88 * 4


def test_r1_entrada_XX_retorna_soma_dos_maiusculos():
    # 'X' = 88; duas ocorrências = 176
    assert digitSum("XX") == 176


def test_r1_entrada_XXXXX_retorna_soma_dos_maiusculos():
    # Cinco ocorrências de 'X' = 440
    assert digitSum("XXXXX") == 88 * 5


def test_r1_entrada_XXXX_com_minusculas_intercaladas():
    # 'x' minúsculo não conta; apenas os quatro 'X' maiúsculos somam 352
    assert digitSum("XxXxXxXx") == 88 * 4
