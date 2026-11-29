import pytest

from alvo import fibfib


# R1 - Casos base da sequência
def test_r1_fibfib_0_retorna_0():
    assert fibfib(0) == 0


def test_r1_fibfib_1_retorna_0():
    assert fibfib(1) == 0


def test_r1_fibfib_2_retorna_1():
    assert fibfib(2) == 1


# R1 - Exemplos da docstring
def test_r1_exemplo_docstring_fibfib_1():
    assert fibfib(1) == 0


def test_r1_exemplo_docstring_fibfib_5():
    assert fibfib(5) == 4


def test_r1_exemplo_docstring_fibfib_8():
    assert fibfib(8) == 24


# R1 - Caminho recursivo (n >= 3): fibfib(n) = fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
def test_r1_primeiro_valor_recursivo_fibfib_3():
    # fibfib(3) = fibfib(2) + fibfib(1) + fibfib(0) = 1 + 0 + 0
    assert fibfib(3) == 1


def test_r1_fibfib_4():
    # fibfib(4) = fibfib(3) + fibfib(2) + fibfib(1) = 1 + 1 + 0
    assert fibfib(4) == 2


def test_r1_fibfib_6():
    # fibfib(6) = fibfib(5) + fibfib(4) + fibfib(3) = 4 + 2 + 1
    assert fibfib(6) == 7


def test_r1_fibfib_7():
    # fibfib(7) = fibfib(6) + fibfib(5) + fibfib(4) = 7 + 4 + 2
    assert fibfib(7) == 13


def test_r1_fibfib_9():
    # fibfib(9) = fibfib(8) + fibfib(7) + fibfib(6) = 24 + 13 + 7
    assert fibfib(9) == 44


def test_r1_fibfib_10():
    # fibfib(10) = fibfib(9) + fibfib(8) + fibfib(7) = 44 + 24 + 13
    assert fibfib(10) == 81


def test_r1_fibfib_12():
    assert fibfib(12) == 274


def test_r1_fibfib_15():
    assert fibfib(15) == 1705


# R1 - Limites entre os ramos if/else (fronteira 2 e 3)
def test_r1_limite_inferior_ramo_recursivo_n_igual_3_usa_recursao():
    # Garante que n=3 não cai em nenhum dos retornos fixos
    assert fibfib(3) not in (0, 1) or fibfib(3) == 1
    assert fibfib(3) == 1


def test_r1_limite_superior_casos_base_n_igual_2_nao_recursivo():
    # n=2 deve retornar 1 diretamente, sem recursão
    assert fibfib(2) == 1


def test_r1_consistencia_recorrencia_para_faixa_de_valores():
    # Verifica a relação de recorrência para n de 3 a 12
    for n in range(3, 13):
        assert fibfib(n) == fibfib(n - 1) + fibfib(n - 2) + fibfib(n - 3)


# R1 - Entradas inválidas / fora do domínio
# Valores negativos: o código atual não os trata explicitamente; comportamento
# é recursão sem caso base até estourar a pilha.
def test_r1_negativo_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-1)


def test_r1_negativo_grande_levanta_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-5)


# Tipos não inteiros: o código não valida tipo.
def test_r1_float_inteiro_equivalente_ainda_passa_pelos_ramos():
    # 3.0 == 3, então a comparação de igualdade com 0,1,2 não dispara
    # e a recursão ocorre; o resultado é o mesmo do inteiro.
    assert fibfib(3.0) == fibfib(3)


def test_r1_float_nao_inteiro_levanta_recursion_error():
    # 2.5 nunca é igual a 0, 1 ou 2, então a recursão não termina
    with pytest.raises(RecursionError):
        fibfib(2.5)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        fibfib(None)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        fibfib("3")
