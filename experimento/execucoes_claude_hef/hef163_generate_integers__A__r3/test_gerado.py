import pytest
from alvo import generate_integers


# R1 — Retorna os dígitos pares entre a e b (inclusive), em ordem crescente.

def test_r1_exemplo_intervalo_crescente():
    # Exemplo da docstring: generate_integers(2, 8) => [2, 4, 6, 8]
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_exemplo_intervalo_invertido():
    # Exemplo da docstring: generate_integers(8, 2) => [2, 4, 6, 8]
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_r1_exemplo_sem_pares_no_intervalo():
    # Exemplo da docstring: generate_integers(10, 14) => []
    assert generate_integers(10, 14) == []


def test_r1_ordem_crescente_independe_da_ordem_dos_argumentos():
    assert generate_integers(2, 8) == generate_integers(8, 2)


def test_r1_resultado_em_ordem_crescente():
    resultado = generate_integers(8, 2)
    assert resultado == sorted(resultado)


def test_r1_intervalo_com_um_unico_inteiro_par():
    # Fronteira: a == b, valor par
    assert generate_integers(4, 4) == [4]


def test_r1_intervalo_com_um_unico_inteiro_impar():
    # Fronteira: a == b, valor ímpar -> nenhum dígito par
    assert generate_integers(5, 5) == []


def test_r1_inclui_extremos_quando_pares():
    # Fronteiras inclusivas: a e b pares devem aparecer no resultado
    resultado = generate_integers(2, 6)
    assert 2 in resultado
    assert 6 in resultado


def test_r1_extremos_impares_nao_entram():
    # Fronteiras ímpares não são pares, portanto não aparecem
    assert generate_integers(1, 9) == [2, 4, 6, 8]


def test_r1_intervalo_de_um_digito_par_fora_do_intervalo_pequeno():
    # Intervalo contendo apenas um par entre ímpares
    assert generate_integers(3, 5) == [4]


def test_r1_apenas_digitos_pares_sao_retornados():
    # Todos os elementos devem ser pares
    resultado = generate_integers(1, 20)
    assert all(x % 2 == 0 for x in resultado)
