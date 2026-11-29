import pytest
from alvo import x_or_y


# R1 — Retorna x quando n é primo; retorna y caso contrário.

def test_r1_exemplo_primo_retorna_x():
    # Exemplo da docstring: 7 é primo, deve retornar x = 34
    assert x_or_y(7, 34, 12) == 34


def test_r1_exemplo_nao_primo_retorna_y():
    # Exemplo da docstring: 15 não é primo, deve retornar y = 5
    assert x_or_y(15, 8, 5) == 5


@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97])
def test_r1_primos_retornam_x(n):
    assert x_or_y(n, 100, 200) == 100


@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 12, 15, 100])
def test_r1_nao_primos_retornam_y(n):
    assert x_or_y(n, 100, 200) == 200


def test_r1_fronteira_menor_primo_retorna_x():
    # 2 é o menor número primo
    assert x_or_y(2, "x", "y") == "x"


def test_r1_fronteira_um_nao_e_primo_retorna_y():
    # 1 não é primo pela definição matemática
    assert x_or_y(1, "x", "y") == "y"


def test_r1_fronteira_zero_nao_e_primo_retorna_y():
    assert x_or_y(0, "x", "y") == "y"


def test_r1_retorna_x_sem_alterar_valor_original():
    # O valor retornado deve ser exatamente o x fornecido
    objeto = object()
    assert x_or_y(7, objeto, 12) is objeto


def test_r1_retorna_y_sem_alterar_valor_original():
    objeto = object()
    assert x_or_y(15, 8, objeto) is objeto
