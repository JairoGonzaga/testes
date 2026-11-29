import pytest
from alvo import get_max_triples


# ---------------------------------------------------------------------------
# R1 - Exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_n5_retorna_1():
    # a = [1, 3, 7, 13, 21]; única tripla válida (1, 7, 13) soma 21
    assert get_max_triples(5) == 1


# ---------------------------------------------------------------------------
# R1 - Valores-limite de n (menor que 3 não há triplas possíveis)
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_0():
    assert get_max_triples(0) == 0


def test_r1_n_um_retorna_0():
    assert get_max_triples(1) == 0


def test_r1_n_dois_retorna_0():
    # Menor n em que o laço externo roda sem gerar triplas
    assert get_max_triples(2) == 0


def test_r1_n_tres_retorna_0():
    # Primeiro n com laço k executando; a = [1, 3, 7] soma 11 (não múltiplo de 3)
    assert get_max_triples(3) == 0


def test_r1_n_quatro_retorna_1():
    # a = [1, 3, 7, 13]; triplas: (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 ✓, (3,7,13)=23
    assert get_max_triples(4) == 1


# ---------------------------------------------------------------------------
# R1 - Caminho do if: soma múltipla de 3 (contagem) vs. não múltipla
# ---------------------------------------------------------------------------

def test_r1_n6_contagem_de_triplas_multiplas_de_3():
    # a = [1, 3, 7, 13, 21, 31]; resto módulo 3 de cada elemento: 1,0,1,1,0,1
    assert get_max_triples(6) == 4










# ---------------------------------------------------------------------------
# R1 - Cálculo de a[i] = i*i - i + 1 (valores de referência)
# ---------------------------------------------------------------------------

def test_r1_formula_a_i_gera_valores_esperados_para_n5():
    # Verifica indiretamente a sequência: para n=5 a contagem deve ser 1
    assert get_max_triples(5) == 1




# ---------------------------------------------------------------------------
# R1 - Entradas maiores (fixação de comportamento para n grande)
# ---------------------------------------------------------------------------





# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro():
    assert isinstance(get_max_triples(5), int)


def test_r1_retorno_nao_negativo_para_n_pequeno():
    for n in range(0, 10):
        assert get_max_triples(n) >= 0


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_n_negativo_retorna_0():
    # range(1, n+1) com n negativo é vazio -> lista vazia -> 0
    assert get_max_triples(-1) == 0


def test_r1_n_negativo_grande_retorna_0():
    assert get_max_triples(-100) == 0


def test_r1_n_float_levanta_typeerror():
    # range() não aceita float
    with pytest.raises(TypeError):
        get_max_triples(5.0)


def test_r1_n_none_levanta_typeerror():
    with pytest.raises(TypeError):
        get_max_triples(None)


def test_r1_n_string_levanta_typeerror():
    with pytest.raises(TypeError):
        get_max_triples("5")
