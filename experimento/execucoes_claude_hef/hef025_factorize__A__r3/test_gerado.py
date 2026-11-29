import pytest
from alvo import factorize


# R1 — Retorna a lista dos fatores primos do inteiro, em ordem crescente,
# com cada fator repetido conforme sua multiplicidade na fatoração,
# e o produto de todos os fatores deve ser igual ao número de entrada.

def test_r1_exemplo_docstring_8():
    # Exemplo da docstring: 8 = 2 * 2 * 2
    assert factorize(8) == [2, 2, 2]


def test_r1_exemplo_docstring_25():
    # Exemplo da docstring: 25 = 5 * 5
    assert factorize(25) == [5, 5]


def test_r1_exemplo_docstring_70():
    # Exemplo da docstring: 70 = 2 * 5 * 7
    assert factorize(70) == [2, 5, 7]


def test_r1_ordem_crescente_dos_fatores():
    # 60 = 2 * 2 * 3 * 5, deve sair em ordem crescente
    resultado = factorize(60)
    assert resultado == sorted(resultado)


def test_r1_fatores_sao_primos():
    # Todos os elementos retornados devem ser primos
    for fator in factorize(360):
        assert fator >= 2
        assert all(fator % d != 0 for d in range(2, int(fator ** 0.5) + 1))


def test_r1_produto_dos_fatores_igual_a_entrada():
    # A entrada deve ser igual ao produto de todos os fatores
    for n in [2, 3, 4, 12, 97, 360, 1024, 9999]:
        produto = 1
        for fator in factorize(n):
            produto *= fator
        assert produto == n


def test_r1_multiplicidade_representada_corretamente():
    # 72 = 2^3 * 3^2 -> cada fator repetido conforme sua multiplicidade
    assert factorize(72) == [2, 2, 2, 3, 3]


def test_r1_numero_primo_retorna_ele_mesmo():
    # Um primo é a própria fatoração
    assert factorize(97) == [97]


def test_r1_menor_primo_fronteira():
    # Fronteira inferior de primo: 2
    assert factorize(2) == [2]


def test_r1_potencia_de_primo():
    # 1024 = 2^10
    assert factorize(1024) == [2] * 10


def test_r1_fatores_repetidos_consecutivos_e_distintos():
    # 1000 = 2^3 * 5^3
    assert factorize(1000) == [2, 2, 2, 5, 5, 5]
