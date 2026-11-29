import pytest
from alvo import odd_count


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_uma_string():
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_exemplo_docstring_duas_strings():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço externo (lista vazia, um elemento, vários elementos)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert odd_count([]) == []


def test_r1_um_elemento_gera_um_resultado():
    assert len(odd_count(['13'])) == 1


def test_r1_varios_elementos_geram_um_resultado_por_elemento():
    resultado = odd_count(['1', '2', '3', '4'])
    assert len(resultado) == 4


def test_r1_ordem_dos_resultados_preserva_ordem_da_entrada():
    resultado = odd_count(['1', '22', '333'])
    assert resultado == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


# ---------------------------------------------------------------------------
# R1 — Contagem de dígitos ímpares (condição int(d) % 2 == 1)
# ---------------------------------------------------------------------------

def test_r1_string_com_todos_pares_conta_zero():
    assert odd_count(['24680']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_string_com_todos_impares_conta_total():
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_digito_zero_nao_e_impar():
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_digito_um_e_impar_limite_inferior():
    assert odd_count(['1']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_digito_nove_e_impar_limite_superior():
    assert odd_count(['9']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_digito_dois_e_par_fronteira():
    assert odd_count(['2']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_mistura_pares_e_impares():
    assert odd_count(['0123456789']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_string_vazia_conta_zero():
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


# ---------------------------------------------------------------------------
# R1 — Formato da string de saída (substituição de n em todas as posições)
# ---------------------------------------------------------------------------

def test_r1_formato_exato_com_contagem_multidigito():
    # contagem >= 10 deve aparecer literalmente em todas as posições
    entrada = ['1' * 12]
    assert odd_count(entrada) == [
        "the number of odd elements 12n the str12ng 12 of the 12nput."
    ]


def test_r1_formato_exato_com_contagem_um_digito_impar():
    assert odd_count(['7']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_formato_exato_com_contagem_zero():
    assert odd_count(['8']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_saida_e_do_tipo_lista():
    assert isinstance(odd_count(['1']), list)


def test_r1_cada_elemento_de_saida_e_string():
    for item in odd_count(['1', '23']):
        assert isinstance(item, str)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: sem tratamento explícito)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        odd_count(None)


def test_r1_caractere_nao_digito_levanta_value_error():
    with pytest.raises(ValueError):
        odd_count(['1a3'])


def test_r1_string_com_sinal_negativo_levanta_value_error():
    with pytest.raises(ValueError):
        odd_count(['-3'])


def test_r1_string_com_espaco_levanta_value_error():
    with pytest.raises(ValueError):
        odd_count(['1 3'])
