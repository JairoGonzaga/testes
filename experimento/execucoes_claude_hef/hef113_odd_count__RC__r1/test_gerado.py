import pytest
from alvo import odd_count


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_uma_string():
    # Exemplo 1 da docstring: '1234567' tem 4 dígitos ímpares (1, 3, 5, 7)
    resultado = odd_count(['1234567'])
    assert resultado == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_exemplo_docstring_duas_strings():
    # Exemplo 2 da docstring: '3' -> 1 ímpar; '11111111' -> 8 ímpares
    resultado = odd_count(['3', "11111111"])
    assert resultado == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço externo e da contagem
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    # Laço externo não executa; res permanece []
    assert odd_count([]) == []


def test_r1_string_vazia_gera_contagem_zero():
    # Laço interno não executa; sum() retorna 0
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_apenas_digitos_pares_gera_zero():
    assert odd_count(['02468']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_apenas_digitos_impares_conta_todos():
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_um_unico_digito_impar():
    assert odd_count(['7']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_um_unico_digito_par():
    assert odd_count(['4']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_zero_isolado_e_par():
    # Valor-limite: 0 é par (0 % 2 == 0), não entra na contagem
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_nove_e_impar_limite_superior():
    # Valor-limite: 9 é o maior dígito e é ímpar
    assert odd_count(['9']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_limite_1_e_9_ambos_impares():
    assert odd_count(['19']) == [
        "the number of odd elements 2n the str2ng 2 of the 2nput."
    ]


def test_r1_limite_0_e_8_ambos_pares():
    assert odd_count(['08']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_mistura_pares_e_impares():
    # 2 ímpares (1, 9) e 3 pares (2, 4, 6)
    assert odd_count(['126490']) == [
        "the number of odd elements 2n the str2ng 2 of the 2nput."
    ]


def test_r1_digitos_repetidos_sao_contados_cada_um():
    assert odd_count(['555']) == [
        "the number of odd elements 3n the str3ng 3 of the 3nput."
    ]


def test_r1_ordem_do_resultado_segue_ordem_da_entrada():
    resultado = odd_count(['1', '22', '333'])
    assert resultado == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


def test_r1_lista_com_strings_vazias_e_nao_vazias():
    resultado = odd_count(['', '1', ''])
    assert resultado == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


def test_r1_quantidade_de_elementos_de_saida_igual_a_entrada():
    entrada = ['1', '2', '3', '4', '5']
    assert len(odd_count(entrada)) == len(entrada)


# ---------------------------------------------------------------------------
# R1 — Formato da string de saída (quando n >= 10 o template é repetido com dois dígitos)
# ---------------------------------------------------------------------------

def test_r1_contagem_dez_gera_string_com_dez():
    # 10 dígitos ímpares: '1111111111'
    assert odd_count(['1111111111']) == [
        "the number of odd elements 10n the str10ng 10 of the 10nput."
    ]


def test_r1_contagem_dezenove_limite_dois_digitos():
    entrada = ['1' * 19]
    assert odd_count(entrada) == [
        "the number of odd elements 19n the str19ng 19 of the 19nput."
    ]


def test_r1_contagem_vinte_e_maior_um_digito_depois_dezena():
    entrada = ['1' * 20]
    assert odd_count(entrada) == [
        "the number of odd elements 20n the str20ng 20 of the 20nput."
    ]


def test_r1_string_longa_mista():
    # 50 caracteres: alterna '1' e '2' -> 25 ímpares
    entrada = ['12' * 25]
    assert odd_count(entrada) == [
        "the number of odd elements 25n the str25ng 25 of the 25nput."
    ]


def test_r1_saida_contem_contagem_repetida_quatro_vezes_no_template():
    resultado = odd_count(['135'])[0]
    assert resultado.count("3") == 4  # n aparece em 4 posições
    assert "the number of odd elements 3n" in resultado


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / fora do domínio (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_numerico_levanta_value_error():
    # int('a') falha: o código não trata entradas não numéricas
    with pytest.raises(ValueError):
        odd_count(['12a4'])


def test_r1_sinal_negativo_levanta_value_error():
    # int('-') falha ao processar '-'
    with pytest.raises(ValueError):
        odd_count(['-1'])


def test_r1_espaco_levanta_value_error():
    with pytest.raises(ValueError):
        odd_count(['1 3'])


def test_r1_ponto_decimal_levanta_value_error():
    with pytest.raises(ValueError):
        odd_count(['1.5'])


def test_r1_elemento_nao_string_inteiro_levanta_type_error():
    # Iterar sobre int lança TypeError
    with pytest.raises(TypeError):
        odd_count([123])


def test_r1_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        odd_count([None])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    # for arr in lst com lst=None
    with pytest.raises(TypeError):
        odd_count(None)


def test_r1_string_unica_nao_lista_itera_caracteres():
    # Passar uma string diretamente: cada caractere vira um "arr"
    # Comportamento atual: cada dígito é tratado como string separada
    resultado = odd_count('13')
    assert resultado == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
    ]
