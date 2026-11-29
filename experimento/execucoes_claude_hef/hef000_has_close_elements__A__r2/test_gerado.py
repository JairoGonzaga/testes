import pytest
from alvo import has_close_elements


# R1 — Verifica se existem dois números na lista cuja distância é menor que o threshold.

def test_r1_exemplo_docstring_retorna_false():
    # Exemplo da docstring: nenhum par está a menos de 0.5 um do outro.
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_retorna_true():
    # Exemplo da docstring: 2.8 e 3.0 estão a 0.2 um do outro (< 0.3).
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_par_proximo_em_posicoes_nao_adjacentes_retorna_true():
    # Os dois números próximos (1.0 e 1.05) não estão lado a lado na lista.
    assert has_close_elements([1.0, 5.0, 9.0, 1.05], 0.1) is True


def test_r1_par_proximo_em_ordem_decrescente_retorna_true():
    assert has_close_elements([3.0, 2.8, 1.0], 0.3) is True


def test_r1_todos_os_pares_distantes_retorna_false():
    assert has_close_elements([1.0, 10.0, 20.0, 30.0], 5.0) is False


def test_r1_distancia_igual_ao_threshold_nao_e_proxima_retorna_false():
    # "Mais próximos que o threshold": distância exatamente igual ao threshold não conta.
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_distancia_logo_abaixo_do_threshold_retorna_true():
    # Fronteira: distância 0.99 < 1.0 deve ser considerada próxima.
    assert has_close_elements([1.0, 1.99], 1.0) is True


def test_r1_lista_vazia_retorna_false():
    # Sem pares, não há dois números próximos.
    assert has_close_elements([], 0.5) is False


def test_r1_lista_com_um_elemento_retorna_false():
    # Sem pares possíveis com um único elemento.
    assert has_close_elements([1.0], 0.5) is False


def test_r1_numeros_repetidos_retornam_true():
    # Dois números iguais têm distância 0, que é menor que qualquer threshold positivo.
    assert has_close_elements([2.0, 2.0], 0.1) is True


def test_r1_numeros_negativos_retornam_true():
    assert has_close_elements([-3.0, -1.0, -2.9], 0.2) is True
