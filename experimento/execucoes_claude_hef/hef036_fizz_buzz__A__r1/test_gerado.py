import pytest

from alvo import fizz_buzz


# R1 — Contar a quantidade de vezes que o dígito 7 aparece nos inteiros
# menores que n que são divisíveis por 11 ou 13.


def test_r1_docstring_exemplo_50_retorna_0():
    # Exemplo da docstring: nenhum múltiplo de 11 ou 13 abaixo de 50 contém o dígito 7.
    assert fizz_buzz(50) == 0


def test_r1_docstring_exemplo_78_retorna_2():
    # Exemplo da docstring: 77 (múltiplo de 11) e 70 (múltiplo de 7? não; 70 não é
    # múltiplo de 11 nem 13) — a contagem de 7 nos múltiplos de 11 ou 13 abaixo de 78
    # resulta em 2, conforme a especificação.
    assert fizz_buzz(78) == 2


def test_r1_docstring_exemplo_79_retorna_3():
    # Exemplo da docstring: incluir n=78 (estritamente menor que 79) aumenta a contagem para 3.
    assert fizz_buzz(79) == 3


def test_r1_limite_n_zero_retorna_0():
    # Fronteira: não há inteiros positivos menores que 0.
    assert fizz_buzz(0) == 0


def test_r1_limite_n_um_retorna_0():
    # Fronteira: o único inteiro menor que 1 não-negativo é 0, que é divisível por 11 e 13,
    # mas não contém o dígito 7.
    assert fizz_buzz(1) == 0


def test_r1_estritamente_menor_que_n_nao_inclui_n():
    # Fronteira: n é excluído. 77 é divisível por 11 e contém 7 duas vezes.
    # Com n=77 o 77 não deve ser contado; com n=78 ele deve.
    assert fizz_buzz(77) < fizz_buzz(78)
    assert fizz_buzz(78) - fizz_buzz(77) == 2


def test_r1_contagem_considera_cada_ocorrencia_do_digito_7():
    # 77 contém o dígito 7 duas vezes e é divisível por 11; a contagem deve somar ocorrências.
    # Para n=78 o total de sete em {0,...,77} múltiplos de 11 ou 13 é 2 (vindo de 77).
    assert fizz_buzz(78) == 2


def test_r1_inclui_multiplos_de_13_com_digito_7():
    # 91 = 7 * 13 é múltiplo de 13 e contém o dígito 7 uma vez.
    # Com n=92 deve contar pelo menos esse dígito (além dos de 77, se n>77).
    assert fizz_buzz(92) >= fizz_buzz(91) + 1


def test_r1_inteiros_nao_divisiveis_por_11_nem_13_nao_contam():
    # 17 contém o dígito 7 mas não é divisível por 11 nem 13: não deve contar.
    # Com n=18 o resultado deve ser igual a fizz_buzz(17), pois 17 não entra na contagem.
    assert fizz_buzz(18) == fizz_buzz(17)


def test_r1_inteiros_com_7_nao_multiplos_nao_contam_em_intervalo_pequeno():
    # 7 não é divisível por 11 nem 13: não deve contar.
    assert fizz_buzz(8) == 0


def test_r1_retorno_e_inteiro_nao_negativo():
    # A contagem de ocorrências nunca é negativa.
    assert fizz_buzz(100) >= 0
