"""Testes de regressão para odd_count.

Fixam o comportamento atual da função em produção. Se qualquer mudança futura
alterar essas saídas, o teste correspondente falhará.
"""
import pytest

from alvo import odd_count


# R1 — Comportamento descrito na docstring (exemplos oficiais)

def test_r1_exemplo_docstring_lista_unica():
    # Exemplo 1 da docstring: uma string com 4 dígitos ímpares (1,3,5,7)
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_exemplo_docstring_lista_multipla():
    # Exemplo 2 da docstring: duas strings, com 1 e 8 ímpares
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


# R1 — Caminhos do laço externo (for arr in lst)

def test_r1_lista_vazia_retorna_lista_vazia():
    # Laço externo não executa: caminho sem iterações
    assert odd_count([]) == []


def test_r1_um_elemento_gera_um_resultado():
    assert odd_count(['5']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_retorno_e_sempre_lista():
    resultado = odd_count(['13'])
    assert isinstance(resultado, list)
    assert len(resultado) == 1
    assert isinstance(resultado[0], str)


def test_r1_ordem_dos_resultados_preserva_ordem_da_entrada():
    assert odd_count(['2', '13', '246']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


# R1 — Caminhos do laço interno (for d in arr) e da expressão int(d)%2==1

def test_r1_string_vazia_conta_zero_impares():
    # Laço interno não executa: n = 0
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_apenas_digitos_pares_conta_zero():
    assert odd_count(['02468']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_apenas_digitos_impares_conta_total():
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_zero_e_par_nao_conta():
    # Valor-limite inferior: '0' é par (0 % 2 == 0)
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_um_e_impar_conta():
    # Valor-limite: '1' é o menor ímpar
    assert odd_count(['1']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_nove_e_impar_conta():
    # Valor-limite superior: '9' é o maior dígito ímpar
    assert odd_count(['9']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_dois_e_oito_sao_pares_fronteira():
    # Dígitos vizinhos dos ímpares, ambos pares
    assert odd_count(['28']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_mistura_pares_e_impares():
    # '1234567' tem 1,3,5,7 ímpares -> 4
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_contagem_com_zeros_intercalados():
    # '1050' tem apenas o '1' ímpar -> 1
    assert odd_count(['1050']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_contagem_com_digito_repetido():
    # '1111' tem 4 ímpares
    assert odd_count(['1111']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_contagem_de_todos_os_digitos_de_0_a_9():
    # '0123456789' tem 1,3,5,7,9 ímpares -> 5
    assert odd_count(['0123456789']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_string_longa_contagem_correta():
    # 30 caracteres, todos '7' -> 30 ímpares
    assert odd_count(['7' * 30]) == [
        "the number of odd elements 30n the str30ng 30 of the 30nput."
    ]


# R1 — Formatação da string de saída (concatenação com str(n))

def test_r1_formato_exato_com_n_zero():
    assert odd_count(['2']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_formato_exato_com_n_um_digito():
    assert odd_count(['1']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_formato_exato_com_n_dois_digitos():
    # Garante que str(n) com dois dígitos aparece em todas as posições
    assert odd_count(['1' * 12]) == [
        "the number of odd elements 12n the str12ng 12 of the 12nput."
    ]


def test_r1_numero_nao_e_prefixado_por_zeros():
    # n=10 deve aparecer como "10", não "010"
    resultado = odd_count(['1' * 10])[0]
    assert "elements 10n" in resultado
    assert "str10ng 10" in resultado
    assert "010" not in resultado


# R1 — Entradas inválidas (comportamento atual, fixado)
# A função não valida entrada: caracteres não numéricos ou não-string
# provocam exceção propagada pelo int() ou pela iteração.

def test_r1_caractere_nao_numerico_levanta_value_error():
    with pytest.raises(ValueError):
        odd_count(['12a4'])


def test_r1_string_com_espaco_levanta_value_error():
    with pytest.raises(ValueError):
        odd_count(['1 3'])


def test_r1_elemento_nao_string_levanta_type_error():
    # Inteiro não é iterável: falha ao iterar sobre o elemento
    with pytest.raises(TypeError):
        odd_count([123])


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        odd_count(None)


def test_r1_string_no_lugar_da_lista_nao_levanta_mas_itera_caracteres():
    # Comportamento atual: uma string é iterável, então cada caractere
    # vira um "arr" e o resultado tem um item por caractere.
    assert odd_count("13") == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
    ]
