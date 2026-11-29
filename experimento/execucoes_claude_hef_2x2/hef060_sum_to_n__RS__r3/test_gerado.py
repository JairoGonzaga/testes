"""Testes de regressão para sum_to_n.

Fixam o comportamento atual (correto e em produção): soma 0 + 1 + ... + n
via sum(range(n + 1)). Qualquer alteração futura que mude esse comportamento
deve fazer algum destes testes falhar.
"""

import pytest

from alvo import sum_to_n


# R1 — Exemplos da docstring


def test_r1_exemplo_docstring_30():
    assert sum_to_n(30) == 465


def test_r1_exemplo_docstring_100():
    assert sum_to_n(100) == 5050


def test_r1_exemplo_docstring_5():
    assert sum_to_n(5) == 15


def test_r1_exemplo_docstring_10():
    assert sum_to_n(10) == 55


def test_r1_exemplo_docstring_1():
    assert sum_to_n(1) == 1


# R1 — Caminho do laço/intervalo: valores-limite e pequenos


def test_r1_limite_inferior_n_zero_retorna_zero():
    # range(1) = [0] -> soma 0
    assert sum_to_n(0) == 0


def test_r1_n_dois_retorna_tres():
    assert sum_to_n(2) == 3


def test_r1_n_tres_retorna_seis():
    assert sum_to_n(3) == 6


def test_r1_n_quatro_retorna_dez():
    assert sum_to_n(4) == 10


def test_r1_vizinhanca_de_um_em_relacao_a_zero():
    # fronteira entre n=0 (sem termos além do zero) e n=1 (primeiro termo real)
    assert sum_to_n(0) == 0
    assert sum_to_n(1) == 1


def test_r1_intervalo_completo_pequeno_fronteira_soma_acumulada():
    # Verifica a propriedade de acumulação para cada n do intervalo
    esperados = {0: 0, 1: 1, 2: 3, 3: 6, 4: 10, 5: 15, 6: 21, 7: 28, 8: 36, 9: 45, 10: 55}
    for n, esperado in esperados.items():
        assert sum_to_n(n) == esperado, f"falhou para n={n}"


def test_r1_incremento_consecutivo_equivale_a_n_mais_um():
    # sum_to_n(n) - sum_to_n(n-1) == n para n >= 1
    for n in range(1, 50):
        assert sum_to_n(n) - sum_to_n(n - 1) == n


# R1 — Valores maiores (grandes entradas)


def test_r1_valor_grande_1000():
    assert sum_to_n(1000) == 500500


def test_r1_valor_grande_10000():
    assert sum_to_n(10000) == 50005000


def test_r1_valor_grande_100000():
    assert sum_to_n(100000) == 5000050000


def test_r1_valor_grande_ultrapassa_32_bits():
    # Python int é de precisão arbitrária; confirma que não há overflow
    assert sum_to_n(1_000_000) == 500000500000


def test_r1_valor_muito_grande_mantem_precisao():
    n = 10**7
    assert sum_to_n(n) == n * (n + 1) // 2


# R1 — Entradas negativas (comportamento atual: range vazio -> 0)


def test_r1_negativo_minus_um_retorna_zero():
    # range(0) vazio -> sum = 0
    assert sum_to_n(-1) == 0


def test_r1_negativo_pequeno_retorna_zero():
    assert sum_to_n(-5) == 0


def test_r1_negativo_grande_retorna_zero():
    assert sum_to_n(-1000) == 0


def test_r1_fronteira_negativo_para_zero():
    # -1 -> 0 ; 0 -> 0 ; 1 -> 1 : a transição ocorre em n=1
    assert sum_to_n(-1) == 0
    assert sum_to_n(0) == 0
    assert sum_to_n(1) == 1


# R1 — Tipos de entrada: o código não valida tipos


def test_r1_booleano_true_comporta_se_como_um():
    # bool é subclasse de int: range(True + 1) == range(2) -> 0 + 1 = 1
    assert sum_to_n(True) == 1


def test_r1_booleano_false_comporta_se_como_zero():
    assert sum_to_n(False) == 0


def test_r1_float_inteiro_levanta_type_error():
    # range() não aceita float: comportamento atual é levantar TypeError
    with pytest.raises(TypeError):
        sum_to_n(5.0)


def test_r1_float_fracionario_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n(5.5)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n("10")


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n(None)


def test_r1_lista_levanta_type_error():
    with pytest.raises(TypeError):
        sum_to_n([1, 2, 3])


# R1 — Tipo de retorno


def test_r1_retorno_e_inteiro():
    assert isinstance(sum_to_n(10), int)


def test_r1_retorno_zero_e_inteiro():
    assert isinstance(sum_to_n(0), int)


def test_r1_retorno_negativo_e_inteiro():
    assert isinstance(sum_to_n(-3), int)
