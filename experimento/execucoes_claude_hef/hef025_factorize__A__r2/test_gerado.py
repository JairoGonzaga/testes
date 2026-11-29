import pytest
from alvo import factorize


# R1 — Retorna a lista de fatores primos do inteiro dado, em ordem crescente,
# com cada fator repetido conforme sua multiplicidade na fatoração, e o produto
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
    # Fatores devem estar em ordem do menor para o maior
    resultado = factorize(60)  # 2 * 2 * 3 * 5
    assert resultado == sorted(resultado)


def test_r1_fatores_sao_primos():
    # Cada elemento retornado deve ser primo
    def eh_primo(x):
        if x < 2:
            return False
        for d in range(2, int(x ** 0.5) + 1):
            if x % d == 0:
                return False
        return True

    resultado = factorize(360)  # 2^3 * 3^2 * 5
    assert all(eh_primo(f) for f in resultado)


def test_r1_produto_dos_fatores_igual_a_entrada():
    # O produto de todos os fatores deve ser igual ao número de entrada
    for n in [2, 12, 97, 100, 360, 1024, 9973]:
        resultado = factorize(n)
        produto = 1
        for f in resultado:
            produto *= f
        assert produto == n


def test_r1_repeticao_conforme_multiplicidade():
    # 2^4 deve aparecer quatro vezes
    assert factorize(16) == [2, 2, 2, 2]


def test_r1_numero_primo_retorna_ele_mesmo():
    # Um primo é a própria fatoração
    assert factorize(97) == [97]


def test_r1_potencia_de_primo_repetida():
    assert factorize(27) == [3, 3, 3]


def test_r1_mistura_de_primos_com_repeticoes():
    # 2^2 * 3 * 5^2 = 300
    assert factorize(300) == [2, 2, 3, 5, 5]


def test_r1_fronteira_entrada_2_menor_primo():
    # Menor primo possível como entrada
    assert factorize(2) == [2]


def test_r1_fronteira_entrada_3():
    assert factorize(3) == [3]


def test_r1_fronteira_entrada_4_menor_composto():
    # Menor composto: 4 = 2 * 2
    assert factorize(4) == [2, 2]


def test_r1_fronteira_potencia_grande_de_2():
    assert factorize(2 ** 20) == [2] * 20


def test_r1_numero_grande_com_fatores_distintos():
    # 1000003 é primo; 999983 * 2 = 1999966 (2 * primo)
    n = 2 * 999983
    assert factorize(n) == [2, 999983]
