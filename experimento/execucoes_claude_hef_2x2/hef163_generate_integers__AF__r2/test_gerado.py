import pytest
from alvo import generate_integers


# R1 — Retorna os dígitos pares entre a e b (inclusive), em ordem crescente.

def test_r1_exemplo_intervalo_crescente():
    # Exemplo da docstring: a < b
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_exemplo_intervalo_invertido():
    # Exemplo da docstring: a > b — o resultado deve ser o mesmo
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_r1_exemplo_sem_pares_no_intervalo():
    # Exemplo da docstring: nenhum dígito par entre 10 e 14
    assert generate_integers(10, 14) == []


def test_r1_ordem_crescente_independente_da_ordem_dos_argumentos():
    assert generate_integers(2, 8) == generate_integers(8, 2)


def test_r1_inclui_limite_inferior_quando_par():
    # a é par e faz parte do intervalo
    assert generate_integers(4, 5) == [4]


def test_r1_inclui_limite_superior_quando_par():
    # b é par e faz parte do intervalo
    assert generate_integers(5, 6) == [6]


def test_r1_limites_iguais_pares():
    # a == b, valor par: retorna apenas esse dígito
    assert generate_integers(4, 4) == [4]


def test_r1_limites_iguais_impares():
    # a == b, valor ímpar: nenhum dígito par
    assert generate_integers(3, 3) == []


def test_r1_intervalo_somente_impares():
    assert generate_integers(1, 1) == []
    assert generate_integers(3, 5) == [4]


def test_r1_apenas_digitos_de_0_a_9_sao_retornados():
    # Os dígitos considerados são de 0 a 9; pares possíveis são 0, 2, 4, 6, 8
    resultado = generate_integers(1, 20)
    assert resultado == [2, 4, 6, 8]
    assert all(d in (0, 2, 4, 6, 8) for d in resultado)


def test_r1_resultado_ordenado_crescentemente():
    resultado = generate_integers(9, 1)
    assert resultado == sorted(resultado)


def test_r1_retorna_lista():
    assert isinstance(generate_integers(2, 8), list)
