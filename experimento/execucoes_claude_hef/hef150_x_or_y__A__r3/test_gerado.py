import pytest
from alvo import x_or_y


# R1 — Retorna x se n for primo; retorna y caso contrário.

def test_r1_exemplo_primo_retorna_x():
    # Exemplo da docstring: 7 é primo -> x (34)
    assert x_or_y(7, 34, 12) == 34


def test_r1_exemplo_nao_primo_retorna_y():
    # Exemplo da docstring: 15 não é primo -> y (5)
    assert x_or_y(15, 8, 5) == 5


@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97])
def test_r1_primos_retornam_x(n):
    assert x_or_y(n, "X", "Y") == "X"


@pytest.mark.parametrize("n", [4, 6, 8, 9, 10, 12, 15, 100])
def test_r1_nao_primos_retornam_y(n):
    assert x_or_y(n, "X", "Y") == "Y"


def test_r1_fronteira_menor_primo_2_retorna_x():
    # Menor número primo (valor-limite inferior de primos)
    assert x_or_y(2, 1, 0) == 1


def test_r1_fronteira_1_nao_e_primo_retorna_y():
    # 1 não é primo pela definição matemática
    assert x_or_y(1, 1, 0) == 0


def test_r1_fronteira_0_nao_e_primo_retorna_y():
    assert x_or_y(0, 1, 0) == 0


def test_r1_retorna_valor_de_x_sem_alteracao():
    # O valor retornado deve ser exatamente x (ou y), não uma transformação
    x_obj = object()
    y_obj = object()
    assert x_or_y(7, x_obj, y_obj) is x_obj
    assert x_or_y(8, x_obj, y_obj) is y_obj
