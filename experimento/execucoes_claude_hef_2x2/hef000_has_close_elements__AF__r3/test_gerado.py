import pytest
from alvo import has_close_elements


# R1 — Verifica se existe algum par de números com distância estritamente
# menor que o threshold dentro da lista.


def test_r1_exemplo_docstring_falso():
    # Exemplo da docstring: nenhum par está a menos de 0.5 um do outro.
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_verdadeiro():
    # Exemplo da docstring: 2.8 e 3.0 estão a 0.2 de distância (< 0.3).
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_par_proximo_em_posicoes_nao_adjacentes():
    # Os dois números próximos não estão lado a lado na lista.
    assert has_close_elements([1.0, 10.0, 20.0, 1.05], 0.1) is True


def test_r1_ordem_dos_elementos_nao_importa():
    # Mesmo par, em ordem invertida, deve produzir o mesmo resultado.
    assert has_close_elements([3.0, 2.8], 0.3) is True
    assert has_close_elements([2.8, 3.0], 0.3) is True


def test_r1_lista_com_todos_elementos_distantes():
    assert has_close_elements([0.0, 1.0, 2.0, 3.0, 4.0], 0.5) is False


def test_r1_negativos_e_positivos():
    # Pares próximos envolvendo números negativos também contam.
    assert has_close_elements([-5.0, -4.9, 10.0], 0.2) is True
    assert has_close_elements([-5.0, 5.0], 1.0) is False


def test_r1_numeros_repetidos_tem_distancia_zero():
    # Dois valores iguais estão a distância 0, menor que qualquer threshold positivo.
    assert has_close_elements([2.0, 2.0], 0.1) is True


# R1 — Fronteiras: a comparação é "mais próximo que" (estritamente menor).


def test_r1_fronteira_distancia_igual_ao_threshold_nao_e_proxima():
    # Distância exatamente igual ao threshold não é "mais próxima que" o threshold.
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_fronteira_distancia_logo_abaixo_do_threshold():
    assert has_close_elements([1.0, 1.9], 1.0) is True


def test_r1_fronteira_distancia_logo_acima_do_threshold():
    assert has_close_elements([1.0, 2.1], 1.0) is False


# R1 — Casos limite de tamanho de lista.


def test_r1_lista_vazia_retorna_false():
    # Sem pares possíveis, não há dois números próximos.
    assert has_close_elements([], 0.5) is False


def test_r1_lista_com_um_elemento_retorna_false():
    assert has_close_elements([1.0], 0.5) is False


def test_r1_lista_com_dois_elementos_distantes():
    assert has_close_elements([1.0, 5.0], 0.5) is False


def test_r1_lista_com_dois_elementos_proximos():
    assert has_close_elements([1.0, 1.2], 0.5) is True


# R1 — Threshold zero ou negativo: nenhuma distância pode ser estritamente menor.


def test_r1_threshold_zero_nao_encontra_pares_com_valores_distintos():
    assert has_close_elements([1.0, 1.0000001], 0.0) is False


def test_r1_threshold_negativo_nunca_encontra_par():
    assert has_close_elements([1.0, 1.0], -1.0) is False
