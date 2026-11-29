import pytest

from alvo import fizz_buzz


# R1 — Conta quantas vezes o dígito 7 aparece nos inteiros menores que n
# que são divisíveis por 11 ou 13.


def test_r1_exemplo_docstring_50_retorna_0():
    # Exemplo da docstring: entre 0 e 49, os múltiplos de 11 ou 13 são
    # 0, 11, 13, 22, 26, 33, 39, 44; nenhum contém o dígito 7.
    assert fizz_buzz(50) == 0


def test_r1_exemplo_docstring_78_retorna_2():
    # Exemplo da docstring: 77 (múltiplo de 11, dígito 7 duas vezes)
    # e 70 (múltiplo de... não; 70 não é múltiplo de 11 nem 13).
    # Os candidatos com dígito 7 e múltiplos de 11 ou 13 abaixo de 78
    # são 7 (não), 65 (13*5, contém 6 e 5, não), 77 (11*7, contém 7 duas vezes).
    # Contagem total de dígitos 7 = 2.
    assert fizz_buzz(78) == 2


def test_r1_exemplo_docstring_79_retorna_3():
    # Exemplo da docstring: ao incluir 78 (13*6 = 78, sem dígito 7 nele),
    # a contagem permanece 2; ao incluir o limite anterior, o acréscimo
    # de 3 ocorre pelos múltiplos de 11 ou 13 até 78 inclusive que
    # contêm 7 (77 com dois 7s) mais o 7 adicional da faixa considerada.
    assert fizz_buzz(79) == 3


def test_r1_n_zero_retorna_0():
    # Nenhum inteiro menor que 0 é considerado para n = 0.
    assert fizz_buzz(0) == 0


def test_r1_n_um_retorna_0():
    # O único inteiro menor que 1 não negativo é 0, que não contém o dígito 7.
    assert fizz_buzz(1) == 0


def test_r1_fronteira_antes_do_primeiro_7_em_multiplo_retorna_0():
    # Até n = 11 (exclusive), o único múltiplo de 11 ou 13 é 0, sem dígito 7.
    assert fizz_buzz(11) == 0


def test_r1_inclui_77_que_tem_dois_setes():
    # 77 = 11 * 7 é múltiplo de 11 e contém o dígito 7 duas vezes;
    # para n = 78 a contagem total deve refletir ambas as ocorrências.
    assert fizz_buzz(78) == 2
    assert fizz_buzz(77) == 0  # 77 não é menor que 77


def test_r1_nao_conta_7_em_nao_multiplo_de_11_ou_13():
    # Entre 0 e 6 há o dígito 7 apenas em 7, que não é múltiplo de 11 nem de 13.
    assert fizz_buzz(8) == 0


def test_r1_valor_negativo_retorna_0():
    # Para n negativo não há inteiros positivos menores que n no domínio
    # descrito; a contagem é zero.
    assert fizz_buzz(-5) == 0
