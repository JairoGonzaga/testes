import pytest
from alvo import odd_count


# R1 — Exemplos da docstring

def test_r1_exemplo_unico_string_com_quatro_impares():
    # '1234567' possui os dígitos ímpares 1, 3, 5, 7 -> 4 ímpares
    resultado = odd_count(['1234567'])
    assert resultado == ["the number of odd elements 4n the str4ng 4 of the 4nput."]


def test_r1_exemplo_multiplas_strings():
    # '3' -> 1 ímpar; '11111111' -> 8 ímpares
    resultado = odd_count(['3', "11111111"])
    assert resultado == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


# R1 — Tamanho e ordem da saída

def test_r1_saida_tem_mesmo_tamanho_da_entrada():
    resultado = odd_count(['1', '2', '3'])
    assert len(resultado) == 3


def test_r1_saida_preserva_ordem_das_strings():
    # Contagens distintas para verificar que a ordem é mantida
    resultado = odd_count(['1', '13', '135'])
    assert resultado == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


# R1 — Fronteiras de contagem de ímpares

def test_r1_string_sem_digitos_impares_conta_zero():
    # Apenas dígitos pares -> 0 ímpares
    resultado = odd_count(['2468'])
    assert resultado == ["the number of odd elements 0n the str0ng 0 of the 0nput."]


def test_r1_string_somente_impares_conta_todos():
    resultado = odd_count(['9'])
    assert resultado == ["the number of odd elements 1n the str1ng 1 of the 1nput."]


def test_r1_string_com_um_unico_digito_par():
    resultado = odd_count(['0'])
    assert resultado == ["the number of odd elements 0n the str0ng 0 of the 0nput."]


def test_r1_string_com_um_unico_digito_impar():
    resultado = odd_count(['7'])
    assert resultado == ["the number of odd elements 1n the str1ng 1 of the 1nput."]


def test_r1_todos_os_digitos_impares_distintos():
    # 1,3,5,7,9 -> 5 ímpares
    resultado = odd_count(['13579'])
    assert resultado == ["the number of odd elements 5n the str5ng 5 of the 5nput."]


def test_r1_contagem_de_dois_digitos_substitui_todas_ocorrencias():
    # 11 ímpares: a contagem deve substituir todas as ocorrências do marcador 'i'
    resultado = odd_count(['1111111111'])
    assert resultado == ["the number of odd elements 10n the str10ng 10 of the 10nput."]


# R1 — Lista vazia

def test_r1_lista_vazia_retorna_lista_vazia():
    assert odd_count([]) == []


# R1 — String vazia (sem dígitos)

def test_r1_string_vazia_conta_zero():
    resultado = odd_count([''])
    assert resultado == ["the number of odd elements 0n the str0ng 0 of the 0nput."]
