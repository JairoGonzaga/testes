import pytest
from alvo import has_close_elements


# R1 — Verifica se existe algum par de números com distância estritamente menor que o threshold.


def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: nenhum par está a menos de 0.5 um do outro
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: 2.8 e 3.0 estão a distância 0.2 < 0.3
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_lista_vazia_retorna_false():
    # Laço externo não executa; retorno final False
    assert has_close_elements([], 1.0) is False


def test_r1_lista_com_um_elemento_retorna_false():
    # Só existe idx == idx2; nenhum par é comparado
    assert has_close_elements([5.0], 10.0) is False


def test_r1_lista_com_dois_elementos_proximos_true():
    assert has_close_elements([1.0, 1.1], 0.5) is True


def test_r1_lista_com_dois_elementos_distantes_false():
    assert has_close_elements([1.0, 10.0], 0.5) is False


def test_r1_distancia_igual_ao_threshold_retorna_false():
    # Comparação é estrita (<): distância == threshold não conta como próxima
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_distancia_logo_abaixo_do_threshold_true():
    # Distância 0.9 < 1.0
    assert has_close_elements([1.0, 1.9], 1.0) is True


def test_r1_distancia_logo_acima_do_threshold_false():
    # Distância 1.1 > 1.0
    assert has_close_elements([1.0, 2.1], 1.0) is False


def test_r1_threshold_zero_retorna_false():
    # Nenhuma distância é estritamente menor que 0 (abs >= 0)
    assert has_close_elements([1.0, 1.0], 0.0) is False


def test_r1_threshold_zero_com_valores_distintos_false():
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) is False


def test_r1_threshold_negativo_retorna_false():
    # abs(...) >= 0 > threshold, logo nunca é True
    assert has_close_elements([1.0, 1.0], -1.0) is False


def test_r1_elementos_iguais_com_threshold_positivo_true():
    # Duplicatas: distância 0 < threshold positivo
    assert has_close_elements([2.0, 2.0], 0.1) is True


def test_r1_elementos_iguais_em_posicoes_distintas_true():
    assert has_close_elements([1.0, 5.0, 9.0, 5.0], 0.5) is True


def test_r1_par_proximo_no_fim_da_lista_true():
    assert has_close_elements([1.0, 4.0, 8.0, 12.0, 12.2], 0.5) is True


def test_r1_par_proximo_no_inicio_da_lista_true():
    assert has_close_elements([1.0, 1.2, 9.0, 20.0], 0.5) is True


def test_r1_ordem_decrescente_com_par_proximo_true():
    assert has_close_elements([9.0, 5.0, 1.0, 1.1], 0.5) is True


def test_r1_ordem_decrescente_sem_par_proximo_false():
    assert has_close_elements([9.0, 5.0, 1.0], 0.5) is False


def test_r1_valores_negativos_true():
    assert has_close_elements([-5.0, -4.8, 3.0], 0.5) is True


def test_r1_valores_negativos_false():
    assert has_close_elements([-5.0, -2.0, 3.0], 0.5) is False


def test_r1_cruzando_zero_true():
    assert has_close_elements([-0.1, 0.1], 0.5) is True


def test_r1_cruzando_zero_false():
    assert has_close_elements([-1.0, 1.0], 0.5) is False


def test_r1_valores_float_pequenos_true():
    assert has_close_elements([0.001, 0.002], 0.01) is True


def test_r1_valores_float_grandes_false():
    assert has_close_elements([1e6, 2e6], 1e5) is False


def test_r1_retorno_e_booleano_true():
    result = has_close_elements([1.0, 1.1], 0.5)
    assert isinstance(result, bool)
    assert result is True


def test_r1_retorno_e_booleano_false():
    result = has_close_elements([1.0, 9.0], 0.5)
    assert isinstance(result, bool)
    assert result is False


def test_r1_par_proximo_entre_muitos_elementos_true():
    numbers = [10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0, 80.0, 90.05]
    assert has_close_elements(numbers, 0.1) is True


def test_r1_nenhum_par_proximo_entre_muitos_elementos_false():
    numbers = [10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 70.0, 80.0, 90.0]
    assert has_close_elements(numbers, 0.5) is False


def test_r1_lista_nao_e_modificada():
    numbers = [1.0, 2.8, 3.0]
    copia = list(numbers)
    has_close_elements(numbers, 0.3)
    assert numbers == copia


@pytest.mark.parametrize(
    "numbers, threshold, esperado",
    [
        ([], 1.0, False),
        ([1.0], 1.0, False),
        ([1.0, 2.0], 1.0, False),
        ([1.0, 1.99], 1.0, True),
        ([1.0, 2.01], 1.0, False),
        ([1.0, 1.0], 0.0, False),
        ([1.0, 1.0], 0.001, True),
    ],
)
def test_r1_valores_limite_parametrizados(numbers, threshold, esperado):
    assert has_close_elements(numbers, threshold) is esperado
