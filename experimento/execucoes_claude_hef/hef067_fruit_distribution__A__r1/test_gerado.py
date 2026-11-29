import pytest
from alvo import fruit_distribution


# R1 — Retorna o número de mangas = total - maçãs - laranjas,
# onde maçãs e laranjas são extraídas da string "X apples and Y oranges".

def test_r1_exemplo_docstring_5_6_19():
    # Exemplo da docstring: 19 - 5 - 6 = 8
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_docstring_zero_apples_1_orange_3():
    # Exemplo da docstring: 3 - 0 - 1 = 2
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_docstring_2_3_100():
    # Exemplo da docstring: 100 - 2 - 3 = 95
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_docstring_100_apples_1_orange_120():
    # Exemplo da docstring: 120 - 100 - 1 = 19
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


def test_r1_quantidade_de_mangas_igual_ao_total_quando_sem_maças_e_laranjas():
    # Fronteira: 0 maçãs e 0 laranjas -> todas as frutas são mangas
    assert fruit_distribution("0 apples and 0 oranges", 10) == 10


def test_r1_resultado_zero_quando_maças_e_laranjas_igualam_total():
    # Fronteira: maçãs + laranjas == total -> nenhuma manga
    assert fruit_distribution("4 apples and 6 oranges", 10) == 0


def test_r1_total_zero_sem_frutas():
    # Fronteira: total zero com 0 maçãs e 0 laranjas
    assert fruit_distribution("0 apples and 0 oranges", 0) == 0


def test_r1_resultado_pode_ser_grande():
    # Valor grande válido
    assert fruit_distribution("1000 apples and 2000 oranges", 10000) == 7000
