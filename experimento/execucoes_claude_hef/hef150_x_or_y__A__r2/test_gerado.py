import pytest
from alvo import x_or_y


# R1 — Retorna x se n for primo; retorna y caso contrário.

def test_r1_exemplo_primo_da_docstring():
    # Exemplo explícito: 7 é primo -> retorna x (34)
    assert x_or_y(7, 34, 12) == 34


def test_r1_exemplo_nao_primo_da_docstring():
    # Exemplo explícito: 15 não é primo -> retorna y (5)
    assert x_or_y(15, 8, 5) == 5


@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97])
def test_r1_primos_retornam_x(n):
    assert x_or_y(n, "x", "y") == "x"


@pytest.mark.parametrize("n", [0, 1, 4, 6, 8, 9, 10, 15, 100])
def test_r1_nao_primos_retornam_y(n):
    assert x_or_y(n, "x", "y") == "y"


def test_r1_fronteira_menor_primo_retorna_x():
    # Fronteira inferior: 2 é o menor número primo
    assert x_or_y(2, "x", "y") == "x"


def test_r1_fronteira_um_nao_e_primo_retorna_y():
    # Fronteira: 1 não é primo por definição
    assert x_or_y(1, "x", "y") == "y"


def test_r1_fronteira_zero_nao_e_primo_retorna_y():
    # Fronteira: 0 não é primo
    assert x_or_y(0, "x", "y") == "y"


def test_r1_retorna_valor_exato_de_x_e_y():
    # O retorno deve ser o próprio objeto x ou y, sem transformação
    x_obj = {"chave": 1}
    y_obj = [1, 2, 3]
    assert x_or_y(7, x_obj, y_obj) is x_obj
    assert x_or_y(8, x_obj, y_obj) is y_obj


def test_r1_x_e_y_podem_ser_valores_quaisquer():
    # x e y são devolvidos independentemente do tipo
    assert x_or_y(13, None, 0) is None
    assert x_or_y(12, None, 0) == 0
