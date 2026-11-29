import pytest
from alvo import fruit_distribution


# R1 — Exemplos da docstring: retorna n - apples - oranges (mangas)

def test_r1_exemplo_5_maças_6_laranjas_total_19():
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_0_maças_1_laranja_total_3():
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_2_maças_3_laranjas_total_100():
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_100_maças_1_laranja_total_120():
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


# R1 — Valores-limite da fórmula: quantidade de mangas igual a zero

def test_r1_sem_mangas_quando_total_igual_a_soma_de_maças_e_laranjas():
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_zero_maças_e_zero_laranjas_com_total_zero():
    assert fruit_distribution("0 apples and 0 oranges", 0) == 0


# R1 — Valores-limite: total igual à soma com apenas um tipo de fruta

def test_r1_somente_maças_total_igual_quantidade_de_maças():
    assert fruit_distribution("7 apples and 0 oranges", 7) == 0


def test_r1_somente_laranjas_total_igual_quantidade_de_laranjas():
    assert fruit_distribution("0 apples and 4 oranges", 4) == 0


# R1 — Cesta com apenas mangas (nenhuma maçã e nenhuma laranja)

def test_r1_cesta_somente_com_mangas():
    assert fruit_distribution("0 apples and 0 oranges", 15) == 15


# R1 — Ordem e formatação do texto não alteram a contagem de mangas

def test_r1_quantidades_grandes_mantem_a_formula():
    assert fruit_distribution("1000 apples and 2000 oranges", 5000) == 2000
