import pytest
from alvo import tri


# ---------------------------------------------------------------------------
# R1 - Caso base: n == 0 retorna [1]
# ---------------------------------------------------------------------------

def test_r1_caso_base_n_zero_retorna_lista_com_um():
    assert tri(0) == [1]


def test_r1_n_zero_retorna_lista_de_tamanho_um():
    assert len(tri(0)) == 1


# ---------------------------------------------------------------------------
# R1 - Valores iniciais da sequencia (n == 1 e n == 2)
# ---------------------------------------------------------------------------

def test_r1_n_um_retorna_primeiros_dois_termos():
    assert tri(1) == [1, 3]


def test_r1_n_dois_retorna_tres_termos():
    assert tri(2) == [1, 3, 2]


# ---------------------------------------------------------------------------
# R1 - Exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_n3():
    assert tri(3) == [1, 3, 2, 8]


# ---------------------------------------------------------------------------
# Ramo "i % 2 == 0" (indice par) -> append(i / 2 + 1)
# ---------------------------------------------------------------------------

def test_r1_ramo_par_n4_quarto_termo_e_tres():
    assert tri(4) == [1, 3, 2, 8, 3]


def test_r1_ramo_par_n6_valores_pares():
    assert tri(6) == [1, 3, 2, 8, 3, 15, 4]


def test_r1_ramo_par_resultado_eh_float_por_divisao():
    # i / 2 usa divisao verdadeira, logo o termo par e float
    resultado = tri(4)
    assert resultado[4] == 3.0
    assert isinstance(resultado[4], float)


# ---------------------------------------------------------------------------
# Ramo "else" (indice impar) -> soma dos dois anteriores + (i + 3) / 2
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_n3_calcula_soma_mais_termo():
    # tri(3) = 2 + 3 + (3 + 3) / 2 = 8
    assert tri(3)[3] == 8


def test_r1_ramo_impar_n5_calcula_soma_mais_termo():
    # tri(5) = 3 + 3 ... conforme implementacao atual
    assert tri(5)[5] == 15


def test_r1_ramo_impar_n7_calcula_soma_mais_termo():
    assert tri(7)[7] == 24


# ---------------------------------------------------------------------------
# Laco for: tamanho do retorno e valores-limite de n
# ---------------------------------------------------------------------------

def test_r1_tamanho_retorno_eh_n_mais_um_para_n_um():
    assert len(tri(1)) == 2


def test_r1_tamanho_retorno_eh_n_mais_um_para_n_dois():
    assert len(tri(2)) == 3


def test_r1_tamanho_retorno_eh_n_mais_um_para_n_grande():
    assert len(tri(10)) == 11


def test_r1_laco_nao_executa_para_n_um():
    # range(2, 2) vazio: apenas os dois valores iniciais
    assert tri(1) == [1, 3]


def test_r1_laco_executa_exatamente_uma_vez_para_n_dois():
    # range(2, 3) tem uma iteracao
    assert len(tri(2)) - len([1, 3]) == 1


# ---------------------------------------------------------------------------
# Sequencia completa para valores maiores (fixa comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_sequencia_completa_n10():
    assert tri(10) == [
        1, 3, 2, 8, 3, 15, 4, 24, 5, 35, 6,
    ]


def test_r1_ultimo_termo_n10():
    assert tri(10)[-1] == 6


# ---------------------------------------------------------------------------
# Entradas de fronteira e invalidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_negativo_retorna_lista_com_um_inicial():
    # range(2, n + 1) com n = -1 e vazio; o codigo nao trata negativos
    assert tri(-1) == [1, 3]


def test_r1_negativo_menor_retorna_lista_com_dois_iniciais():
    assert tri(-5) == [1, 3]


def test_r1_tipo_float_nao_inteiro_gera_erro():
    # range() exige inteiro: entrada float levanta TypeError
    with pytest.raises(TypeError):
        tri(2.5)


def test_r1_tipo_string_gera_erro():
    with pytest.raises(TypeError):
        tri("3")


def test_r1_tipo_none_gera_erro():
    with pytest.raises(TypeError):
        tri(None)
