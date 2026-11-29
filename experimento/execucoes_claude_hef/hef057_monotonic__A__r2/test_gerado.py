import pytest

from alvo import monotonic


# R1 — A lista é monotonicamente crescente ou decrescente => True
# R1 — Caso contrário => False


def test_r1_exemplo_crescente_da_docstring():
    # Exemplo da docstring: lista estritamente crescente
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_exemplo_nao_monotonico_da_docstring():
    # Exemplo da docstring: sobe, desce e sobe novamente
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_exemplo_decrescente_da_docstring():
    # Exemplo da docstring: lista estritamente decrescente
    assert monotonic([4, 1, 0, -10]) is True


def test_r1_lista_crescente_simples():
    assert monotonic([1, 2, 3]) is True


def test_r1_lista_decrescente_simples():
    assert monotonic([3, 2, 1]) is True


def test_r1_lista_nao_monotonica_sobe_e_desce():
    assert monotonic([1, 3, 2]) is False


def test_r1_lista_nao_monotonica_desce_e_sobe():
    assert monotonic([3, 1, 2]) is False


def test_r1_lista_nao_monotonica_oscilando():
    assert monotonic([1, 5, 2, 6, 3]) is False


def test_r1_lista_vazia_e_monotonica():
    # Lista vazia: não há elementos que violem a ordem
    assert monotonic([]) is True


def test_r1_lista_com_um_elemento_e_monotonica():
    assert monotonic([42]) is True


def test_r1_lista_com_dois_elementos_crescentes():
    assert monotonic([1, 2]) is True


def test_r1_lista_com_dois_elementos_decrescentes():
    assert monotonic([2, 1]) is True


def test_r1_elementos_iguais_consecutivos_crescente_nao_estrito():
    # "Monotonicamente crescente" admite valores iguais consecutivos
    assert monotonic([1, 1, 2, 3]) is True


def test_r1_elementos_iguais_consecutivos_decrescente_nao_estrito():
    assert monotonic([3, 2, 2, 1]) is True


def test_r1_todos_elementos_iguais():
    assert monotonic([5, 5, 5, 5]) is True


def test_r1_igualdades_com_quebra_de_monotonia():
    # Iguais no meio, mas com subida seguida de descida
    assert monotonic([1, 1, 3, 2]) is False


def test_r1_valores_negativos_crescentes():
    assert monotonic([-10, -5, 0, 7]) is True


def test_r1_valores_negativos_nao_monotonicos():
    assert monotonic([-10, -5, -7]) is False


def test_r1_valores_de_ponto_flutuante():
    assert monotonic([0.1, 0.5, 0.75]) is True
    assert monotonic([0.9, 0.5, 0.75]) is False


def test_r1_fronteira_dois_elementos_iguais():
    assert monotonic([7, 7]) is True
