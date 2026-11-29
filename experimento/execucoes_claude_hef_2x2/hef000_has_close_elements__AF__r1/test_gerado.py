import pytest
from alvo import has_close_elements


# R1 — Verifica se existem dois números na lista cuja distância é menor que o threshold.

def test_r1_exemplo_docstring_sem_pares_proximos():
    # Exemplo da docstring: nenhum par está a menos de 0.5 um do outro.
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_com_par_proximo():
    # Exemplo da docstring: 2.8 e 3.0 estão a distância 0.2 < 0.3.
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_par_proximo_em_posicoes_nao_adjacentes():
    # Os dois números próximos (1.0 e 1.1) não são vizinhos na lista.
    assert has_close_elements([1.0, 5.0, 9.0, 1.1], 0.2) is True


def test_r1_lista_com_um_unico_elemento_retorna_false():
    # Sem dois números não há par a comparar.
    assert has_close_elements([1.0], 0.5) is False


def test_r1_lista_vazia_retorna_false():
    # Sem elementos não há par a comparar.
    assert has_close_elements([], 0.5) is False


def test_r1_numeros_repetidos_sao_proximos():
    # Dois valores idênticos têm distância 0, que é menor que qualquer threshold positivo.
    assert has_close_elements([2.0, 2.0], 0.1) is True


# R1 — Valores-limite: a comparação é estritamente "menor que" o threshold.

def test_r1_fronteira_distancia_igual_ao_threshold_retorna_false():
    # Distância exatamente igual ao threshold não é "menor que" o threshold.
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_fronteira_distancia_logo_abaixo_do_threshold_retorna_true():
    # Distância um pouco menor que o threshold deve ser considerada próxima.
    assert has_close_elements([1.0, 1.9], 1.0) is True


def test_r1_fronteira_distancia_logo_acima_do_threshold_retorna_false():
    # Distância um pouco maior que o threshold não é próxima.
    assert has_close_elements([1.0, 2.1], 1.0) is False


def test_r1_threshold_zero_nunca_considera_proximos():
    # Nenhuma distância é estritamente menor que zero, mesmo para valores repetidos
    # ou muito próximos.
    assert has_close_elements([1.0, 1.0], 0.0) is False
    assert has_close_elements([1.0, 1.000001], 0.0) is False


def test_r1_threshold_negativo_nunca_considera_proximos():
    # Nenhuma distância (não negativa) é menor que um threshold negativo.
    assert has_close_elements([1.0, 1.0], -0.5) is False


def test_r1_numeros_negativos_sao_avaliados_pela_distancia():
    # A proximidade depende da distância absoluta entre os valores.
    assert has_close_elements([-3.0, -2.9, 5.0], 0.2) is True
    assert has_close_elements([-3.0, -1.0, 5.0], 0.2) is False
