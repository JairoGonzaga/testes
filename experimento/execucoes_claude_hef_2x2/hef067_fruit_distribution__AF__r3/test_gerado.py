import pytest
from alvo import fruit_distribution


# R1 — Exemplos da docstring: retorna n - maçãs - laranjas

def test_r1_exemplo_5_maçãs_6_laranjas_total_19():
    # 19 - 5 - 6 = 8
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_zero_maçãs_1_laranja_total_3():
    # 3 - 0 - 1 = 2
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_2_maçãs_3_laranjas_total_100():
    # 100 - 2 - 3 = 95
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_100_maçãs_1_laranja_total_120():
    # 120 - 100 - 1 = 19
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


# R1 — Fronteiras: quantidades zero e distribuição que resulta em zero mangas

def test_r1_fronteira_zero_maçãs_e_zero_laranjas_retorna_total():
    # n - 0 - 0 = n
    assert fruit_distribution("0 apples and 0 oranges", 10) == 10


def test_r1_fronteira_total_igual_à_soma_retorna_zero_mangas():
    # 7 - 3 - 4 = 0
    assert fruit_distribution("3 apples and 4 oranges", 7) == 0


def test_r1_fronteira_total_zero_sem_frutas_retorna_zero():
    # 0 - 0 - 0 = 0
    assert fruit_distribution("0 apples and 0 oranges", 0) == 0


# R1 — Ordem das frutas na string não altera o resultado (fórmula é a mesma)

def test_r1_ordem_da_string_nao_altera_resultado():
    # Mesmas quantidades de maçãs e laranjas, somente o total importa: 19 - 5 - 6 = 8
    assert fruit_distribution("6 oranges and 5 apples", 19) == 8
