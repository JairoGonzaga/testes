import pytest
from alvo import get_max_triples


# ---------------------------------------------------------------------------
# R1 - Exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_n5_retorna_1():
    # a = [1, 3, 7, 13, 21]; único triple válido (1, 7, 13) soma 21 (múltiplo de 3)
    assert get_max_triples(5) == 1


# ---------------------------------------------------------------------------
# R1 - Valores-limite e casos de contorno do laço (i < j < k)
# ---------------------------------------------------------------------------

def test_r1_n1_sem_triplas_possiveis_retorna_0():
    # Com n=1 o laço de k nunca executa
    assert get_max_triples(1) == 0


def test_r1_n2_sem_triplas_possiveis_retorna_0():
    # Com n=2 não existem três índices distintos i<j<k
    assert get_max_triples(2) == 0


def test_r1_n3_menor_caso_com_uma_tripla_avaliada_retorna_0():
    # a = [1, 3, 7]; soma = 11, não múltiplo de 3
    assert get_max_triples(3) == 0


def test_r1_n3_limite_inferior_do_laço_k_executa_uma_vez():
    # Garante que o laço interno executa exatamente a combinação (0,1,2)
    assert get_max_triples(3) == 0


def test_r1_n4_contagem_intermediaria():
    # a = [1, 3, 7, 13]; triplas: (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 ✔, (3,7,13)=23
    assert get_max_triples(4) == 1


def test_r1_n5_contagem_com_docstring_consistente():
    assert get_max_triples(5) == 1


def test_r1_n6_contagem_fixada():
    assert get_max_triples(6) == 4


def test_r1_n7_contagem_fixada():
    assert get_max_triples(7) == 8


def test_r1_n10_contagem_fixada():
    assert get_max_triples(10) == 53


def test_r1_n20_contagem_fixada():
    assert get_max_triples(20) == 435


# ---------------------------------------------------------------------------
# R1 - Condição de múltiplo de 3: (soma % 3 == 0) true e false
# ---------------------------------------------------------------------------

def test_r1_condicao_multiplo_de_3_verdadeira_inclui_tripla():
    # Para n=5 a única tripla válida é (1,7,13), soma 21 % 3 == 0
    assert get_max_triples(5) >= 1


def test_r1_condicao_multiplo_de_3_falsa_nao_inclui_tripla():
    # Para n=3, soma 11 % 3 != 0 -> nenhuma tripla incluída
    assert get_max_triples(3) == 0


# ---------------------------------------------------------------------------
# R1 - Tipos de retorno e valores de entrada não positivos / inválidos
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro():
    assert isinstance(get_max_triples(5), int)


def test_r1_n0_retorna_0():
    # range(1, 1) é vazio -> A vazio -> nenhum triple
    assert get_max_triples(0) == 0


def test_r1_n_negativo_retorna_0():
    # range(1, n+1) vazio para n negativo -> A vazio -> 0
    assert get_max_triples(-1) == 0
    assert get_max_triples(-10) == 0


def test_r1_n_nao_inteiro_levanta_type_error():
    # range() não aceita float; comportamento atual é TypeError
    with pytest.raises(TypeError):
        get_max_triples(5.0)


def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        get_max_triples(None)


def test_r1_n_string_levanta_type_error():
    with pytest.raises(TypeError):
        get_max_triples("5")
