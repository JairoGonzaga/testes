import pytest
from alvo import odd_count


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_uma_string():
    # Exemplo 1 da docstring: '1234567' tem 4 dígitos ímpares (1, 3, 5, 7)
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_exemplo_docstring_duas_strings():
    # Exemplo 2 da docstring: '3' tem 1 ímpar; '11111111' tem 8 ímpares
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


# ---------------------------------------------------------------------------
# R1 - Caminhos do laço externo e da lista
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    # Laço externo não executa; retorno é lista vazia
    assert odd_count([]) == []


def test_r1_retorno_é_lista():
    resultado = odd_count(['13'])
    assert isinstance(resultado, list)


def test_r1_uma_string_um_elemento_de_saida():
    assert len(odd_count(['2468'])) == 1


def test_r1_preserva_ordem_das_strings():
    entrada = ['1', '22', '333']
    saida = odd_count(entrada)
    assert saida == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


def test_r1_tamanho_saida_igual_tamanho_entrada():
    entrada = ['1', '2', '3', '4', '5']
    assert len(odd_count(entrada)) == len(entrada)


# ---------------------------------------------------------------------------
# R1 - Caminhos da contagem de dígitos ímpares (sum com condição)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_conta_zero():
    # Laço interno não executa; n = 0
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_apenas_pares_conta_zero():
    assert odd_count(['02468']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_apenas_ímpares_conta_todos():
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_zero_é_par_nao_conta():
    # Valor-limite: '0' é par (0 % 2 == 0), não deve ser contado
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_um_é_ímpar_conta():
    # Valor-limite inferior dos ímpares
    assert odd_count(['1']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_nove_é_ímpar_conta():
    # Valor-limite superior dos dígitos ímpares
    assert odd_count(['9']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_limite_par_ímpar_adjacentes():
    # 0 (par) e 1 (ímpar) lado a lado; 8 (par) e 9 (ímpar)
    assert odd_count(['01']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]
    assert odd_count(['89']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_todos_os_digitos_possiveis():
    # 0..9 contém 5 ímpares (1,3,5,7,9)
    assert odd_count(['0123456789']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_digito_repetido_é_contado_cada_ocorrencia():
    assert odd_count(['1111']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_contagem_maior_que_nove_formata_multidigito():
    # n >= 10 gera string com dois caracteres em todas as posições
    entrada = ['1' * 12]
    assert odd_count(entrada) == [
        "the number of odd elements 12n the str12ng 12 of the 12nput."
    ]


# ---------------------------------------------------------------------------
# R1 - Formatação da string de saída (conteúdo literal do template)
# ---------------------------------------------------------------------------

def test_r1_template_prefixo_literal():
    saida = odd_count(['7'])[0]
    assert saida.startswith("the number of odd elements ")


def test_r1_template_substitui_todas_as_ocorrencias_do_numero():
    # O mesmo n aparece em 4 posições do template
    saida = odd_count(['1357'])[0]
    assert saida == "the number of odd elements 4n the str4ng 4 of the 4nput."


def test_r1_template_termina_com_ponto():
    assert odd_count(['1'])[0].endswith("nput.")


# ---------------------------------------------------------------------------
# R1 - Múltiplas strings com contagens distintas (independência entre elementos)
# ---------------------------------------------------------------------------

def test_r1_contagens_independentes_entre_strings():
    entrada = ['2', '13', '246', '1357']
    assert odd_count(entrada) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 4n the str4ng 4 of the 4nput.",
    ]


def test_r1_string_vazia_no_meio_da_lista():
    entrada = ['1', '', '3']
    assert odd_count(entrada) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
    ]


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: sem validação explícita)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_levanta_erro():
    # Iterar sobre um inteiro gera TypeError
    with pytest.raises(TypeError):
        odd_count(123)


def test_r1_none_levanta_erro():
    with pytest.raises(TypeError):
        odd_count(None)


def test_r1_elemento_nao_string_levanta_erro():
    # Iterar sobre um inteiro dentro da lista gera TypeError
    with pytest.raises(TypeError):
        odd_count([12345])


def test_r1_caractere_nao_digito_levanta_erro():
    # int('a') gera ValueError
    with pytest.raises(ValueError):
        odd_count(['12a4'])


def test_r1_espaco_em_string_levanta_erro():
    # int(' ') gera ValueError
    with pytest.raises(ValueError):
        odd_count(['1 3'])
