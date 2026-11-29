import pytest
from alvo import factorize


# R1 — Retorna a lista de fatores primos do inteiro dado, em ordem crescente,
# repetindo cada fator conforme sua multiplicidade na fatoração, e o produto
# de todos os fatores deve ser igual ao número de entrada.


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
    # 60 = 2 * 2 * 3 * 5; os fatores devem estar em ordem crescente
    resultado = factorize(60)
    assert resultado == sorted(resultado)


def test_r1_todos_os_fatores_sao_primos():
    # Cada elemento retornado deve ser primo
    def eh_primo(x):
        if x < 2:
            return False
        for d in range(2, int(x ** 0.5) + 1):
            if x % d == 0:
                return False
        return True

    resultado = factorize(360)  # 360 = 2^3 * 3^2 * 5
    assert all(eh_primo(f) for f in resultado)


def test_r1_multiplicidade_repetida_e_respeitada():
    # 360 = 2^3 * 3^2 * 5 -> [2, 2, 2, 3, 3, 5]
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


def test_r1_produto_dos_fatores_igual_a_entrada():
    for n in [2, 8, 25, 70, 97, 360, 1024, 999983]:
        resultado = factorize(n)
        produto = 1
        for f in resultado:
            produto *= f
        assert produto == n


def test_r1_numero_primo_retorna_ele_mesmo():
    # Um primo é seu próprio único fator primo
    assert factorize(97) == [97]


def test_r1_potencia_de_primo_repete_o_fator():
    # 2^10 = 1024 -> dez vezes o fator 2
    assert factorize(1024) == [2] * 10


def test_r1_menor_primo_como_entrada():
    # Valor-limite: 2 é o menor primo
    assert factorize(2) == [2]


def test_r1_fatores_repetidos_consecutivos():
    # 2^2 * 3^3 = 108 -> [2, 2, 3, 3, 3]
    assert factorize(108) == [2, 2, 3, 3, 3]
