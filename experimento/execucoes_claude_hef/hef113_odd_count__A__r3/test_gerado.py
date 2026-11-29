import pytest
from alvo import odd_count


# R1 — Exemplos da docstring

def test_r1_exemplo_unico_string_1234567():
    # String '1234567' tem dígitos ímpares 1,3,5,7 => 4 ímpares
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_exemplo_multiplas_strings():
    # '3' tem 1 ímpar; '11111111' tem 8 ímpares
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


# R1 — Contagem de dígitos ímpares e substituição de todas as ocorrências de 'i'

def test_r1_todos_pares_resulta_zero():
    # '2468' não tem dígitos ímpares => 0
    assert odd_count(['2468']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_todos_impares_resulta_quantidade_total():
    # '13579' tem 5 dígitos ímpares
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_contagem_mista():
    # '0123456789' tem ímpares 1,3,5,7,9 => 5
    assert odd_count(['0123456789']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_substitui_todas_ocorrencias_do_i():
    # Cada 'i' do template deve ser substituído pelo mesmo número,
    # inclusive em 'str4ng' e '4nput' (ocorrências além da primeira)
    resultado = odd_count(['7'])[0]
    assert resultado == "the number of odd elements 1n the str1ng 1 of the 1nput."
    assert "i" not in resultado


# R1 — Ordem e tamanho da lista de saída

def test_r1_mantem_ordem_das_strings():
    entrada = ['2', '13', '1357']
    assert odd_count(entrada) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 4n the str4ng 4 of the 4nput.",
    ]


def test_r1_saida_tem_mesmo_tamanho_da_entrada():
    entrada = ['1', '22', '333', '4444']
    assert len(odd_count(entrada)) == len(entrada)


# R1 — Valores-limite

def test_r1_lista_vazia_retorna_lista_vazia():
    assert odd_count([]) == []


def test_r1_string_unica_com_um_digito_impar():
    assert odd_count(['1']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_string_unica_com_um_digito_par():
    assert odd_count(['8']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_string_com_contagem_dois_digitos():
    # Contagem maior que 9 não é coberta pela regra de substituição de um dígito;
    # usamos apenas contagens de um dígito, que é o domínio do exemplo.
    entrada = ['1111111111']  # 10 ímpares
    assert odd_count(entrada) == [
        "the number of odd elements 10n the str10ng 10 of the 10nput."
    ]
