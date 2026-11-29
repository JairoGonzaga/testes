import pytest
from alvo import odd_count


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_string_unica():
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


def test_r1_ordem_dos_resultados_preservada():
    resultado = odd_count(['1', '22', '333'])
    assert resultado == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


# ---------------------------------------------------------------------------
# R1 — Contagem de dígitos ímpares: valores-limite (0 e 1 dígitos ímpares,
# todos ímpares, todos pares, dígito único par/ímpar)
# ---------------------------------------------------------------------------

def test_r1_zero_impares_string_so_pares():
    assert odd_count(['2468']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_zero_impares_com_zero():
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_um_impar_unico_digito():
    assert odd_count(['1']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_um_impar_entre_pares():
    assert odd_count(['2462']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ] or odd_count(['24{}2'.format(3)]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_um_impar_entre_pares_explicito():
    assert odd_count(['243']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_todos_impares_uma_string():
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_todos_digitos_impares_repetidos():
    assert odd_count(['11111111']) == [
        "the number of odd elements 8n the str8ng 8 of the 8nput."
    ]


def test_r1_digito_nove_e_impar():
    assert odd_count(['9']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_digito_oito_e_par():
    assert odd_count(['8']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_mistura_pares_e_impares():
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


# ---------------------------------------------------------------------------
# R1 — String vazia (sem dígitos): contagem 0
# ---------------------------------------------------------------------------

def test_r1_string_vazia_gera_contagem_zero():
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_lista_com_string_vazia_e_nao_vazia():
    assert odd_count(['', '7']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
    ]


# ---------------------------------------------------------------------------
# R1 — Formato da saída: a contagem aparece em todas as 4 posições
# ---------------------------------------------------------------------------

def test_r1_contagem_substituida_em_todas_as_posicoes():
    n = 3
    esperado = (
        "the number of odd elements " + str(n) + "n the str" + str(n)
        + "ng " + str(n) + " of the " + str(n) + "nput."
    )
    assert odd_count(['135']) == [esperado]


def test_r1_contagem_maior_que_nove_formatada_como_texto():
    assert odd_count(['1' * 12]) == [
        "the number of odd elements 12n the str12ng 12 of the 12nput."
    ]


# ---------------------------------------------------------------------------
# R1 — Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(odd_count(['1']), list)


def test_r1_elementos_do_retorno_sao_strings():
    assert all(isinstance(x, str) for x in odd_count(['1', '2']))


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: int() levanta ValueError
# para caracteres não numéricos; entrada não-lista levanta TypeError)
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_numerico_levanta_valueerror():
    with pytest.raises(ValueError):
        odd_count(['12a4'])


def test_r1_string_com_espaco_levanta_valueerror():
    with pytest.raises(ValueError):
        odd_count(['1 3'])


def test_r1_string_com_sinal_negativo_levanta_valueerror():
    with pytest.raises(ValueError):
        odd_count(['-3'])


def test_r1_elemento_nao_string_levanta_typeerror():
    with pytest.raises(TypeError):
        odd_count([123])


def test_r1_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        odd_count(None)
