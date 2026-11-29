import pytest
from alvo import odd_count


# R1 — Exemplos da docstring

def test_r1_exemplo_unico_com_digitos_mistos():
    # '1234567' possui 4 dígitos ímpares (1, 3, 5, 7)
    entrada = ['1234567']
    esperado = ["the number of odd elements 4n the str4ng 4 of the 4nput."]
    assert odd_count(entrada) == esperado


def test_r1_exemplo_multiplas_strings():
    # '3' possui 1 ímpar; '11111111' possui 8 ímpares
    entrada = ['3', "11111111"]
    esperado = [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]
    assert odd_count(entrada) == esperado


# R1 — Cada elemento de saída corresponde à string de mesma posição

def test_r1_saida_preserva_ordem_das_entradas():
    # '2468' possui 0 ímpares; '13579' possui 5 ímpares
    entrada = ['2468', '13579']
    esperado = [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 5n the str5ng 5 of the 5nput.",
    ]
    assert odd_count(entrada) == esperado


def test_r1_saida_tem_mesmo_tamanho_da_entrada():
    entrada = ['1', '2', '3', '4']
    assert len(odd_count(entrada)) == len(entrada)


# R1 — Contagem de dígitos ímpares: todos ímpares, todos pares, mistura

def test_r1_todos_digitos_pares_resultam_em_zero():
    entrada = ['0246']
    esperado = ["the number of odd elements 0n the str0ng 0 of the 0nput."]
    assert odd_count(entrada) == esperado


def test_r1_todos_digitos_impares():
    entrada = ['13579']
    esperado = ["the number of odd elements 5n the str5ng 5 of the 5nput."]
    assert odd_count(entrada) == esperado


# R1 — Valores-limite

def test_r1_string_com_um_unico_digito_impar():
    entrada = ['7']
    esperado = ["the number of odd elements 1n the str1ng 1 of the 1nput."]
    assert odd_count(entrada) == esperado


def test_r1_string_com_um_unico_digito_par():
    entrada = ['8']
    esperado = ["the number of odd elements 0n the str0ng 0 of the 0nput."]
    assert odd_count(entrada) == esperado


def test_r1_lista_vazia_retorna_lista_vazia():
    assert odd_count([]) == []


def test_r1_string_com_zeros_a_esquerda_conta_apenas_impares():
    # '007' possui 1 ímpar (o 7)
    entrada = ['007']
    esperado = ["the number of odd elements 1n the str1ng 1 of the 1nput."]
    assert odd_count(entrada) == esperado


# R1 — Substituição de TODAS as ocorrências de "i" pelo número de ímpares

def test_r1_substituicao_de_todas_as_ocorrencias_de_i():
    # Contagem = 3; o template deve trocar todos os "i" por "3"
    entrada = ['135']
    esperado = ["the number of odd elements 3n the str3ng 3 of the 3nput."]
    assert odd_count(entrada) == esperado


def test_r1_saida_e_lista_de_strings():
    resultado = odd_count(['1234'])
    assert isinstance(resultado, list)
    assert all(isinstance(item, str) for item in resultado)
