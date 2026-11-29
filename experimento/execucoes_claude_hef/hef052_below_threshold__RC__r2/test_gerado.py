import pytest

from alvo import below_threshold


# R1 — Retorna True se todos os números da lista forem menores que o limite t.


def test_r1_exemplo_docstring_todos_abaixo_retorna_true():
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_um_elemento_nao_abaixo_retorna_false():
    assert below_threshold([1, 20, 4, 10], 5) is False


def test_r1_lista_vazia_retorna_true():
    # Nenhum elemento viola a condição, então o laço não executa e retorna True.
    assert below_threshold([], 0) is True


def test_r1_lista_vazia_com_threshold_negativo_retorna_true():
    assert below_threshold([], -100) is True


def test_r1_lista_com_um_elemento_abaixo_retorna_true():
    assert below_threshold([3], 4) is True


def test_r1_lista_com_um_elemento_igual_ao_limite_retorna_false():
    # Limite inferior da comparação: e >= t com e == t deve retornar False.
    assert below_threshold([5], 5) is False


def test_r1_lista_com_um_elemento_acima_do_limite_retorna_false():
    assert below_threshold([6], 5) is False


def test_r1_elemento_um_abaixo_do_limite_retorna_true():
    # Limite do outro lado da comparação: e == t - 1 deve retornar True.
    assert below_threshold([4], 5) is True


def test_r1_primeiro_elemento_viola_retorna_false():
    assert below_threshold([10, 1, 2], 5) is False


def test_r1_ultimo_elemento_viola_retorna_false():
    assert below_threshold([1, 2, 10], 5) is False


def test_r1_elemento_do_meio_viola_retorna_false():
    assert below_threshold([1, 10, 2], 5) is False


def test_r1_todos_elementos_violam_retorna_false():
    assert below_threshold([7, 8, 9], 5) is False


def test_r1_todos_elementos_abaixo_do_limite_retorna_true():
    assert below_threshold([0, 1, 2, 3], 4) is True


def test_r1_valores_negativos_abaixo_do_limite_retorna_true():
    assert below_threshold([-10, -5, -3], 0) is True


def test_r1_valores_negativos_com_violacao_retorna_false():
    assert below_threshold([-10, -5, 1], 0) is False


def test_r1_elemento_igual_ao_limite_no_meio_retorna_false():
    assert below_threshold([1, 5, 2], 5) is False


def test_r1_threshold_zero_com_zero_retorna_false():
    assert below_threshold([0], 0) is False


def test_r1_threshold_zero_com_negativo_retorna_true():
    assert below_threshold([-1], 0) is True


def test_r1_threshold_negativo_com_elemento_maior_retorna_false():
    assert below_threshold([0], -1) is False


def test_r1_threshold_negativo_com_elemento_menor_retorna_true():
    assert below_threshold([-5], -1) is True


def test_r1_lista_com_duplicatas_abaixo_do_limite_retorna_true():
    assert below_threshold([2, 2, 2], 3) is True


def test_r1_lista_com_duplicatas_igual_ao_limite_retorna_false():
    assert below_threshold([2, 3, 2, 3], 3) is False


def test_r1_valores_grandes_abaixo_do_limite_retorna_true():
    assert below_threshold([10**9, 10**9 - 1], 10**9 + 1) is True


def test_r1_valores_grandes_igual_ao_limite_retorna_false():
    assert below_threshold([10**9], 10**9) is False


def test_r1_retorna_booleano_true_explicito():
    resultado = below_threshold([1], 2)
    assert isinstance(resultado, bool)
    assert resultado is True


def test_r1_retorna_booleano_false_explicito():
    resultado = below_threshold([3], 2)
    assert isinstance(resultado, bool)
    assert resultado is False


def test_r1_para_na_primeira_violacao_nao_avalia_restante():
    # O laço retorna False ao encontrar o primeiro elemento que viola a condição.
    # Um elemento não comparável após a violação não deve ser alcançado.
    class Sentinela:
        def __ge__(self, outro):
            raise AssertionError("elemento posterior não deveria ser avaliado")

    assert below_threshold([10, Sentinela()], 5) is False


def test_r1_lista_de_floats_abaixo_do_limite_retorna_true():
    assert below_threshold([1.5, 2.5], 3) is True


def test_r1_lista_de_floats_igual_ao_limite_retorna_false():
    assert below_threshold([3.0], 3) is False


def test_r1_entrada_invalida_threshold_nao_numerico_levanta_typeerror():
    # Comparação entre int e str não é suportada pelo Python 3.
    with pytest.raises(TypeError):
        below_threshold([1, 2], "5")


def test_r1_entrada_invalida_elemento_nao_numerico_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, "x"], 5)


def test_r1_entrada_invalida_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold(None, 5)


def test_r1_entrada_invalida_threshold_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, 2], None)
