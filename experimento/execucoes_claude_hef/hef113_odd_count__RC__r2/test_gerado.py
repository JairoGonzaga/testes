import pytest
from alvo import odd_count


# R1 — Comportamento descrito na docstring:
# para cada string de dígitos, conta os dígitos ímpares e monta a frase
# substituindo todos os "i" pelo número de ímpares.


def _esperado(n):
    """Constrói a string esperada conforme o formato do código atual."""
    return ("the number of odd elements " + str(n) + "n the str" + str(n)
            + "ng " + str(n) + " of the " + str(n) + "nput.")


# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_lista_unica():
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_exemplo_docstring_duas_strings():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


# --- Caminhos e valores-limite do laço e da contagem ---

def test_r1_lista_vazia_retorna_lista_vazia():
    # Laço externo não executa
    assert odd_count([]) == []


def test_r1_string_vazia_conta_zero_ímpares():
    # Laço interno não executa; n = 0
    assert odd_count(['']) == [_esperado(0)]


def test_r1_string_sem_impares_zero():
    # Todos os dígitos pares: nenhum ramo True em int(d)%2==1
    assert odd_count(['02468']) == [_esperado(0)]


def test_r1_apenas_zero_conta_zero():
    assert odd_count(['0']) == [_esperado(0)]


def test_r1_apenas_um_impar_limite_inferior():
    # Menor valor ímpar possível como contagem positiva
    assert odd_count(['1']) == [_esperado(1)]


def test_r1_apenas_nove_impar_limite_superior_digito():
    # 9 é o maior dígito e é ímpar
    assert odd_count(['9']) == [_esperado(1)]


def test_r1_todos_pares_nao_contados():
    assert odd_count(['24680']) == [_esperado(0)]


def test_r1_todos_impares_contados():
    assert odd_count(['13579']) == [_esperado(5)]


def test_r1_mistura_pares_e_impares():
    # Limite entre par e ímpar: 0 é par, 1 é ímpar
    assert odd_count(['0101']) == [_esperado(2)]


def test_r1_todos_digitos_de_0_a_9():
    # Cobre cada dígito uma vez: ímpares 1,3,5,7,9 -> 5
    assert odd_count(['0123456789']) == [_esperado(5)]


def test_r1_numero_grande_de_ímpares_repetidos():
    # 8 ímpares, com o mesmo valor aparecendo em vários dígitos
    assert odd_count(["11111111"]) == [_esperado(8)]




# --- Múltiplas entradas e ordem preservada ---

def test_r1_ordem_das_saidas_preservada():
    assert odd_count(['2', '13', '', '0']) == [
        _esperado(0),
        _esperado(2),
        _esperado(0),
        _esperado(0),
    ]


def test_r1_uma_saida_por_entrada():
    entrada = ['1', '22', '333', '4444']
    saida = odd_count(entrada)
    assert len(saida) == len(entrada)


def test_r1_entradas_repetidas_geram_saidas_repetidas():
    assert odd_count(['7', '7']) == [_esperado(1), _esperado(1)]


# --- Formato da string de saída (substituição de "i" pelo número) ---

def test_r1_formato_contem_o_numero_em_todas_as_posicoes():
    resultado = odd_count(['135'])[0]
    assert resultado == "the number of odd elements 3n the str3ng 3 of the 3nput."


def test_r1_formato_numero_zero_em_todas_as_posicoes():
    resultado = odd_count(['246'])[0]
    assert resultado == "the number of odd elements 0n the str0ng 0 of the 0nput."


def test_r1_saida_é_lista_de_strings():
    saida = odd_count(['1', '2'])
    assert isinstance(saida, list)
    assert all(isinstance(x, str) for x in saida)


# --- Entradas inválidas (comportamento atual) ---

def test_r1_entrada_nao_lista_string_levanta_erro():
    # Iterar sobre uma string daria caracteres; passar int não é iterável
    with pytest.raises(TypeError):
        odd_count(123)


def test_r1_none_como_lista_levanta_erro():
    with pytest.raises(TypeError):
        odd_count(None)


def test_r1_elemento_nao_digito_levanta_erro():
    # int('a') gera ValueError
    with pytest.raises(ValueError):
        odd_count(['1a3'])


def test_r1_elemento_com_espaco_levanta_erro():
    with pytest.raises(ValueError):
        odd_count(['1 3'])


def test_r1_elemento_nao_string_levanta_erro():
    # Inteiro não é iterável por caractere
    with pytest.raises(TypeError):
        odd_count([123])
