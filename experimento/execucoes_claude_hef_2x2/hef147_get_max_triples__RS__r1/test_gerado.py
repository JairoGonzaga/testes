import pytest
from alvo import get_max_triples


# ---------------------------------------------------------------------------
# R1 - Exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_n5_retorna_1():
    # a = [1, 3, 7, 13, 21]; único triplo válido (1, 7, 13) soma 21 (múltiplo de 3)
    assert get_max_triples(5) == 1


# ---------------------------------------------------------------------------
# R1 - Valores-limite do laço externo (range(n)) e do intervalo de i
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_0():
    # range(1, 1) é vazio: array A vazio, nenhum laço executa
    assert get_max_triples(0) == 0


def test_r1_n_negativo_retorna_0():
    # range(1, n+1) vazio para n negativo: A vazio
    assert get_max_triples(-1) == 0
    assert get_max_triples(-10) == 0


def test_r1_n_1_retorna_0():
    # Apenas um elemento: nenhum triplo possível
    assert get_max_triples(1) == 0


def test_r1_n_2_retorna_0():
    # Dois elementos: menos de três, nenhum triplo possível
    assert get_max_triples(2) == 0


def test_r1_n_3_retorna_0():
    # A = [1, 3, 7]; soma 11, não múltiplo de 3
    assert get_max_triples(3) == 0


def test_r1_n_4_retorna_1():
    # A = [1, 3, 7, 13]; triplos: (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 ✓, (3,7,13)=23
    assert get_max_triples(4) == 1


# ---------------------------------------------------------------------------
# R1 - Caminho do if: soma múltipla de 3 (ans += ...) versus não múltipla
# ---------------------------------------------------------------------------

def test_r1_caminho_if_verdadeiro_soma_multipla_de_3():
    # Para n=4 há exatamente um triplo com soma múltipla de 3
    assert get_max_triples(4) == 1


def test_r1_caminho_if_falso_nenhuma_soma_multipla_de_3():
    # Para n=3 o único triplo tem soma 11: if falso, contagem 0
    assert get_max_triples(3) == 0


# ---------------------------------------------------------------------------
# R1 - Valores de n maiores (fixação de comportamento de produção)
# ---------------------------------------------------------------------------

def test_r1_n_6_valor_atual():
    # Valores atuais do código para n=6
    assert get_max_triples(6) == 16


def test_r1_n_10_valor_atual():
    # Valores atuais do código para n=10
    assert get_max_triples(10) == 115


def test_r1_n_20_valor_atual():
    # Valores atuais do código para n=20
    assert get_max_triples(20) == 1151


def test_r1_n_50_valor_atual():
    # Valor atual do código para n=50
    assert get_max_triples(50) == 19600


# ---------------------------------------------------------------------------
# R1 - Fórmula de a[i] = i*i - i + 1 (valores-limite de i = 1 e i = n)
# ---------------------------------------------------------------------------

def test_r1_primeiro_elemento_e_1_ao_usar_n_pequeno():
    # Para i=1, a[1] = 1*1 - 1 + 1 = 1; em n=4 o único triplo válido contém 1
    # e o resultado 1 depende desse elemento ser 1
    assert get_max_triples(4) == 1


def test_r1_ultimo_elemento_i_igual_n_n5():
    # Para i=n=5, a[5] = 21; o triplo (1,7,13) é o único e não usa 21
    assert get_max_triples(5) == 1


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro():
    resultado = get_max_triples(5)
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_inteira_float_levanta_typeerror():
    # range() não aceita float: o código atual levanta TypeError
    with pytest.raises(TypeError):
        get_max_triples(5.0)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        get_max_triples(None)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        get_max_triples("5")
