import pytest
from alvo import generate_integers


# R1 — Retorna os dígitos pares entre a e b (inclusive), em ordem crescente.

def test_r1_exemplo_intervalo_crescente():
    # Exemplo da docstring: a < b
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_exemplo_intervalo_invertido():
    # Exemplo da docstring: a > b deve produzir o mesmo resultado
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_r1_exemplo_sem_pares_no_intervalo():
    # Exemplo da docstring: nenhum dígito par entre 10 e 14
    assert generate_integers(10, 14) == []


def test_r1_resultado_em_ordem_crescente_independente_da_ordem_dos_argumentos():
    assert generate_integers(8, 2) == sorted(generate_integers(2, 8))


def test_r1_inclui_limites_quando_sao_pares():
    # Os limites a e b fazem parte do intervalo (inclusivo)
    assert generate_integers(2, 2) == [2]
    assert generate_integers(4, 4) == [4]


def test_r1_limite_impar_nao_entra_no_resultado():
    assert generate_integers(1, 1) == []
    assert generate_integers(3, 3) == []


def test_r1_apenas_digitos_pares_sao_retornados():
    # Dígitos são 0 a 9; apenas 0, 2, 4, 6, 8 são pares
    resultado = generate_integers(1, 9)
    assert resultado == [2, 4, 6, 8]
    assert all(d in (0, 2, 4, 6, 8) for d in resultado)


def test_r1_intervalo_de_um_unico_digito_par_inclui_zero():
    assert generate_integers(0, 0) == [0]


def test_r1_intervalo_que_inclui_zero():
    assert generate_integers(0, 3) == [0, 2]


def test_r1_intervalo_amplo_retorna_todos_os_digitos_pares():
    assert generate_integers(0, 9) == [0, 2, 4, 6, 8]


def test_r1_resultado_e_lista():
    assert isinstance(generate_integers(2, 8), list)


def test_r1_elementos_sem_duplicatas():
    resultado = generate_integers(0, 9)
    assert len(resultado) == len(set(resultado))
